# Decision Tree Integration - User Guide

## Overview
The BaZi Academic Profiling app now uses a **Decision Tree Machine Learning model** to predict a user's learning style based on their BaZi chart.

## How It Works

### 1. Features Used by the Model
The model analyzes 7 features extracted from the BaZi chart:
- **Five Elements Percentages**: Wood%, Fire%, Earth%, Metal%, Water%
- **Ten Gods Counts**: Direct Resource (DR) count, Indirect Resource (IR) count

### 2. Predictions
The model predicts one of 4 learning styles:
- **Visual**: Best with diagrams, charts, and visual aids
- **Auditory**: Best with lectures and discussions
- **Read/Write**: Best with written materials and note-taking
- **Kinesthetic**: Best with hands-on, practical learning

### 3. Current Performance
With the demo dataset (60 records):
- **Accuracy**: 83.33%
- **Most Important Features**: Fire% (39.7%), Earth% (36.0%), Metal% (16.6%)

## Using Your Own Data

### Step 1: Prepare Your CSV File
Replace the file `data/bazi_data.csv` with your actual 60 records.

**Required columns:**
```csv
wood_pct,fire_pct,earth_pct,metal_pct,water_pct,dr_count,ir_count,learning_style
25.0,37.5,12.5,12.5,12.5,1,0,Visual
```

**Tips:**
- Each row = 1 person's data
- `learning_style` should be: Visual, Auditory, Read/Write, or Kinesthetic
- Percentages should add up to ~100% per row
- Counts should be integers (0, 1, 2, etc.)

### Step 2: Retrain the Model
After updating the CSV, run:
```bash
python -m backend.train_model
```

This will:
- Load your new data
- Train a fresh Decision Tree
- Save `backend/model.joblib` (the trained model)
- Display accuracy metrics

### Step 3: Restart the App
```bash
python -m backend.main
```

The app will automatically load the new model and use it for predictions.

## Fallback Behavior
If no trained model is found (`model.joblib` missing), the app will automatically fall back to the original **rule-based logic**.

## Model Files
- `backend/model.joblib` - The trained Decision Tree classifier
- `backend/model_metadata.joblib` - Feature names and class labels
- `data/bazi_data.csv` - Training data

## Advanced: Model Parameters
You can adjust the Decision Tree parameters in `backend/train_model.py`:
- `max_depth=4` - Maximum tree depth (prevents overfitting)
- `min_samples_split=5` - Minimum samples to split a node
- `min_samples_leaf=2` - Minimum samples at leaf nodes

For small datasets (60 records), keep these conservative to avoid overfitting.

## Next Steps
1. Replace `data/bazi_data.csv` with your real data
2. Retrain the model
3. Test predictions with the app running
4. (Optional) Fine-tune model parameters for better accuracy
