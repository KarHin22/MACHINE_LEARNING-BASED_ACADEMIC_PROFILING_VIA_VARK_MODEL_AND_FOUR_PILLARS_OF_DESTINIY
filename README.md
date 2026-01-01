# Machine Learning-Based Academic Profiling via VARK Model and Four Pillars of Destiny

This repository contains the source code for the detailed Final Year Project (FYP) submitted to Southern University College. The project integrates traditional Chinese metaphysics (BaZi/Four Pillars of Destiny) with modern machine learning techniques to generate personalised academic profiles for students using the VARK learning model.

## Project Details

*   **Student 1 Name**: Chee Kar Hin | **Student ID**: D240082B
*   **Student 2 Name**: Tua Jia Le | **Student ID**: D240111B
*   **Course Code**: CSIS3103
*   **Course Name**: Project II
*   **Programme**: Diploma in Information Technology
*   **Supervisor**: Ts. Chan Ler-Kuan
*   **Co-Supervisor**: Noor Fatihah Binti Mazlam
*   **Department**: Department of Computer Science
*   **Faculty**: Faculty of Engineering and Information Technology
*   **Institution**: Southern University College

---

## Abstract

This project aims to bridge the gap between ancient metaphysical personality profiling and contemporary educational psychology. By calculating the "Ten Gods" (Shi Shen) from a user's BaZi chart, the system utilises a Decision Tree classifier to predict their dominant VARK learning style (Visual, Auditory, Read/Write, Kinesthetic). Furthermore, it employs Generative AI (Google Gemini LLM) to synthesise these insights into actionable, personalised study recommendations.

## Key Features

*   **BaZi Calculation Engine**: Accurate conversion of Solar dates to the Sexagenary Cycle (GanZhi) with support for "Unknown Time" input.
*   **Ten Gods Profiling**: Extraction of metaphysical personality indicators (e.g., Direct Resource, Seven Killings).
*   **Five Elements Visualisation**: Dynamic radar charts displaying the user's elemental balance (Wood, Fire, Earth, Metal, Water).
*   **Intelligent Profiling**:
    *   **Machine Learning**: Decision Tree model to classify learning styles.
    *   **Generative AI**: Context-aware academic advice generated via the Google Gemini API.

## Technology Stack

*   **Backend**: Python (FastAPI, Uvicorn)
*   **Frontend**: HTML5, CSS3, Vanilla JavaScript, Chart.js
*   **AI & Machine Learning**: Scikit-Learn (Decision Tree), Google Generative AI (Gemini)
*   **Core Libraries**: `lunar-python` (BaZi logic), `pandas`, `joblib`

## Installation & Setup

### Prerequisites
*   Python 3.8+
*   Git

### 1. Clone the Repository
```bash
git clone https://github.com/KarHin22/MACHINE_LEARNING-BASED_ACADEMIC_PROFILING_VIA_VARK_MODEL_AND_FOUR_PILLARS_OF_DESTINIY.git
cd MACHINE_LEARNING-BASED_ACADEMIC_PROFILING_VIA_VARK_MODEL_AND_FOUR_PILLARS_OF_DESTINIY
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your Google Gemini API key:
```ini
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the Application
Start the local server:
```bash
uvicorn backend.main:app --reload
```
Access the application at: `http://localhost:8000`

## Usage Guide
1.  Enter birth details (Year, Month, Day, Time) on the home page.
2.  If the birth time is unknown, check the "Unknown Time" box.
3.  Click "Calculate".
4.  View the generated BaZi chart, Five Elements radar chart, and the AI-generated Academic Profile.

## Training the Model (Optional)
To retrain the decision tree with new data:
1.  Place your dataset in `data/bazi_data.csv`.
2.  Run the training script:
    ```bash
    python -m backend.train_model
    ```

## Disclaimer

### Important Notice
This BaZi calculator is currently in **alpha testing** with a specific research objective. For this phase, we only require your **birth hour** (not minutes). This approach helps us focus on broader time segments for pattern analysis. 
*Please note: Results are for reference only. For important life decisions, consult a qualified practitioner.*

### Legal Disclaimer
The content provided, including but not limited to recommendations, interpretations, and BaZi calculations, is intended solely for **informational and educational purposes**. We make no representations or warranties of any kind, express or implied, regarding the accuracy, reliability, or completeness of this information.

This material **does not constitute professional advice**, and should not be relied upon for making personal, financial, or business decisions. By using this information, you acknowledge and agree that we shall not be held liable for any loss, damage, or consequences arising from its use. For personalised advice, please consult a licensed or qualified professional consultant.