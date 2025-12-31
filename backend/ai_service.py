import random
import os
import joblib
import pandas as pd
from dotenv import load_dotenv

# Explicitly load .env file from the project root
# Go up one level from 'backend' to root
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(root_dir, '.env')
load_dotenv(env_path)

class AIService:
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.model = None
        self.model_metadata = None
        
        # Try to load the trained model
        model_path = os.path.join(os.path.dirname(__file__), 'model.joblib')
        metadata_path = os.path.join(os.path.dirname(__file__), 'model_metadata.joblib')
        
        if os.path.exists(model_path) and os.path.exists(metadata_path):
            try:
                self.model = joblib.load(model_path)
                self.model_metadata = joblib.load(metadata_path)
                print(f"✓ Decision Tree model loaded successfully")
                print(f"  Classes: {self.model_metadata['classes']}")
            except Exception as e:
                print(f"Warning: Failed to load model: {e}")
                print("Falling back to rule-based profiling")
        else:
            print("Info: No trained model found. Using rule-based profiling.")
            print(f"  To train a model, run: python -m backend.train_model")

    def _extract_features_from_bazi(self, bazi_data):
        """
        Extract features from BaZi data for ML model input.
        Returns a list of Ten Gods counts in the same order as training features.
        """
        ten_gods = bazi_data.get("ten_gods", {})
        
        # Count each of the 10 gods
        # Map Chinese names to counts
        ten_gods_map = {
            '比肩': 'friend',           # Friend
            '劫财': 'rob_wealth',       # Rob Wealth
            '食神': 'eating_god',       # Eating God
            '伤官': 'hurting_officer',  # Hurting Officer
            '偏财': 'indirect_wealth',  # Indirect Wealth
            '正财': 'direct_wealth',    # Direct Wealth
            '七杀': 'seven_killings',   # Seven Killings
            '正官': 'direct_officer',   # Direct Officer
            '偏印': 'indirect_resource',# Indirect Resource (IR)
            '正印': 'direct_resource'   # Direct Resource (DR)
        }
        
        # Initialize counts
        counts = {
            'friend': 0,
            'rob_wealth': 0,
            'eating_god': 0,
            'hurting_officer': 0,
            'indirect_wealth': 0,
            'direct_wealth': 0,
            'seven_killings': 0,
            'direct_officer': 0,
            'indirect_resource': 0,
            'direct_resource': 0
        }
        
        # Count occurrences in ten_gods dict
        for position, god_str in ten_gods.items():
            if position == 'day_stem':  # Skip day master
                continue
            # Extract Chinese name from the string (e.g., "Direct Resource (DR) 正印" -> "正印")
            for chinese_name in ten_gods_map.keys():
                if chinese_name in str(god_str):
                    english_key = ten_gods_map[chinese_name]
                    counts[english_key] += 1
                    break
        
        # Return in same order as training: 
        # ['比肩_count', '劫财_count', '食神_count', '伤官_count', '偏财_count', 
        #  '正财_count', '七杀_count', '正官_count', '偏印_count', '正印_count']
        return [
            counts['friend'],
            counts['rob_wealth'],
            counts['eating_god'],
            counts['hurting_officer'],
            counts['indirect_wealth'],
            counts['direct_wealth'],
            counts['seven_killings'],
            counts['direct_officer'],
            counts['indirect_resource'],
            counts['direct_resource']
        ]

    def _predict_learning_style(self, bazi_data):
        """
        Use ML model to predict learning style if available.
        Returns tuple: (learning_style, confidence, method_used)
        """
        if self.model is None:
            return None, 0.0, "rule-based"
        
        try:
            features = self._extract_features_from_bazi(bazi_data)
            
            # Fix: Create DataFrame with feature names to avoid sklearn warning
            feature_names = self.model_metadata.get('feature_columns', [])
            if feature_names and len(features) == len(feature_names):
                features_df = pd.DataFrame([features], columns=feature_names)
                input_data = features_df
            else:
                input_data = [features]

            # Predict
            prediction = self.model.predict(input_data)[0]
            
            # Get probability/confidence if available
            if hasattr(self.model, 'predict_proba'):
                proba = self.model.predict_proba(input_data)[0]
                confidence = max(proba)
            else:
                confidence = 1.0  # Decision trees don't have built-in confidence, but we can use 1.0
            
            return prediction, confidence, "ml-model"
        except Exception as e:
            print(f"Error during prediction: {e}")
            return None, 0.0, "rule-based"

    
    def generate_profiling(self, bazi_data):
        """
        Generate academic profiling and learning style recommendations.
        Uses ML model for classification + Google Gemini API for explanation.
        """
        
        # Extract key info
        day_master = bazi_data.get("day_master", "Unknown")
        ten_gods = bazi_data.get("ten_gods", {})
        
        # Try to predict learning style using ML
        predicted_style, confidence, method = self._predict_learning_style(bazi_data)
        
        # --- 1. Construct the Prompt for Gemini ---
        
        ml_context = ""
        if predicted_style:
            ml_context = f"""
            SYSTEM DIAGNOSIS:
            The system's Machine Learning model analyzed the user's chart statistics (Five Elements & Ten Gods count).
            - Predicted Learning Style: {predicted_style}
            - Prediction Confidence: {confidence:.2f}
            - Method: {method}
            
            Please incorporate this diagnosis into your analysis. Explain WHY the chart supports being a "{predicted_style}" learner.
            If the chart contradicts this (e.g. extremely strong Water but ML said Visual), you can gently nuance it, but generally trust the diagnosis.
            """
        
        prompt = f"""
        You are an expert in BaZi (Four Pillars of Destiny) and Academic Profiling.
        Analyze the following student's BaZi chart and provide an academic profile.
        
        STUDENT DATA:
        - Day Master: {day_master}
        - Ten Gods Structure: {ten_gods}
        - Five Elements: {bazi_data.get("five_elements", {})}
        
        {ml_context}
        
        TASK:
        1. Analyze their academic strengths and weaknesses based on the Ten Gods (e.g., Resource star = fast learner/memory, Output star = creative/expressive).
        2. recommending specific study methods.
        3. Explain their Learning Style (VARK) based on the chart + ML prediction.
        
        OUTPUT FORMAT (JSON):
        Return ONLY a JSON object with this structure (no markdown code blocks):
        {{
            "analysis": {{
                "en": "markdown text here...",
                "zh": "markdown text here..."
            }}
        }}
        
        The "en" and "zh" fields should contain the full analysis in English and Chinese respectively.
        Use Markdown formatting (bold, bullet points) inside the text strings.
        """

        # --- 2. Call Gemini API (Real or Mock) ---
        
        response_data = None
        
        # Try using Real API if key is present
        # User requested GEMINI_API_KEY
        api_key = self.api_key or os.getenv("GEMINI_API_KEY")
        
        # DEBUG PRINT: Check if key exists (don't print the actual key for security)
        if api_key:
            print(f"DEBUG: Found API Key (Length: {len(api_key)})")
        else:
            print("DEBUG: No API Key found in environment variables.")
            # Double check current working directory
            print(f"DEBUG: Current CWD: {os.getcwd()}")
        
        if api_key:
            try:
                import google.generativeai as genai
                import json
                
                genai.configure(api_key=api_key)
                
                # Using Gemini 2.5 Flash Preview
                model = genai.GenerativeModel('gemini-2.5-flash-preview-09-2025')
                
                print(f"Contacting Google Gemini API ({model.model_name})...")
                
                # More detailed prompt for personalized recommendations
                prompt = f"""
                You are an expert in BaZi (Four Pillars of Destiny) and Academic Profiling.
                Analyze the following student's BaZi chart and provide an highly personalized academic profile.
                DO NOT giving generic textbook answers. Tailor the advice to this specific combination of stars.
                
                STUDENT DATA:
                - Day Master: {day_master}
                - Ten Gods Structure: {ten_gods}
                - Five Elements: {bazi_data.get("five_elements", {})}
                
                {ml_context}
                
                TASK:
                1. **Analysis**: Analyze their academic strengths/weaknesses based on their specific Ten Gods interactions.
                2. **Learning Style**: Explain their learning style combining the BaZi chart and the Machine Learning prediction.
                3. **Strategic Recommendations**: Provide 3 concrete, actionable study strategies unique to this chart. (e.g. "Since you have strong Rob Wealth, study in groups to trigger competitive motivation").
                
                OUTPUT FORMAT (JSON):
                Return ONLY a JSON object with this structure:
                {{
                    "analysis": {{
                        "en": "markdown text...",
                        "zh": "markdown text..."
                    }}
                }}
                """
                
                # Set generation config for JSON response
                generation_config = genai.types.GenerationConfig(
                    temperature=0.7,
                    response_mime_type="application/json"
                )
                
                response = model.generate_content(
                    prompt, 
                    generation_config=generation_config
                )
                
                # Parse JSON from response
                text_response = response.text
                print("✓ Received response from Gemini API")
                
                response_data = json.loads(text_response)
                
            except Exception as e:
                print(f"Error calling Gemini API: {e}")
                print("Falling back to mock implementation...")
        else:
            print("Info: No GEMINI_API_KEY found in environment. Using mock implementation.")

        # --- 3. Fallback / Mock Response (if API fails or no key) ---
        
        if not response_data:
            response_data = self._generate_mock_response(day_master, ten_gods, predicted_style)
            
        return response_data

    def _generate_mock_response(self, day_master, ten_gods, predicted_style):
        """Fallback rule-based response generator"""
        # Check for DR/IR presence
        has_dr = any("Direct Resource" in str(v) for v in ten_gods.values())
        has_ir = any("Indirect Resource" in str(v) for v in ten_gods.values())
        
        predicted_style = predicted_style or "Flexible"
        
        learning_style_text_en = f"**Predicted Learning Style (ML):** {predicted_style}"
        learning_style_text_zh = f"**预测学习风格 (机器学习):** {predicted_style}"
        
        dr_text_en = "You have **Direct Resource (正印)** in your chart, which indicates a strong ability to absorb structured knowledge." if has_dr else ""
        ir_text_en = "You have **Indirect Resource (偏印)** in your chart, suggesting you are an unconventional learner who relies on intuition." if has_ir else ""
        
        dr_text_zh = "您的命盘中有 **正印 (Direct Resource)**，这表明您有很强的吸收结构化知识的能力。" if has_dr else ""
        ir_text_zh = "您的命盘中有 **偏印 (Indirect Resource)**，这表明您是一个非传统的学习者，依赖直觉。" if has_ir else ""

        return {
            "analysis": {
                "en": f"""
### BaZi Academic Analysis (Mock Mode)
*Note: Add AI_API_KEY to .env to enable full AI analysis.*

Your Day Master is **{day_master}**. 
Based on your chart, here is your academic profile:

{dr_text_en}
{ir_text_en}

{learning_style_text_en}

**Recommendations:**
Focus on structured learning environments and use your predicted style ({predicted_style}) to your advantage.
                """,
                "zh": f"""
### 八字学业分析 (模拟模式)
*注意: 请在 .env 文件中添加 AI_API_KEY 以启用完整 AI 分析。*

您的日主是 **{day_master}**。
根据您的命盘，这是您的学业概况：

{dr_text_zh}
{ir_text_zh}

{learning_style_text_zh}

**建议:**
专注于结构化的学习环境，并利用您的预测风格 ({predicted_style}) 来提升学习效率。
                """
            }
        }
