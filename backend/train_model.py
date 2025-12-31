import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def train_model():
    """
    Train a Decision Tree model for predicting learning styles based on Ten Gods (十神) data.
    """
    # Load data
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'bazi_data.csv')
    
    if not os.path.exists(data_path):
        print(f"ERROR: Data file not found at {data_path}")
        print("Please create the data/bazi_data.csv file with your training data.")
        return
    
    print(f"Loading data from {data_path}...")
    
    # Read CSV with tab delimiter (your data appears to be tab-separated)
    df = pd.read_csv(data_path, sep='\t')
    
    # Remove the old dummy data rows (first 60 rows with old format)
    # Keep only rows that have the new column structure
    if 'V_score' not in df.columns:
        print("ERROR: Expected columns not found. Please ensure your CSV has:")
        print("  - V_score, A_score, R_score, K_score (VARK scores)")
        print("  - 比肩_count, 劫财_count, 食神_count, etc. (Ten Gods counts)")
        return
    
    # Filter out rows with missing VARK scores
    df = df.dropna(subset=['V_score', 'A_score', 'R_score', 'K_score'])
    
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Define features (Ten Gods counts)
    feature_columns = [
        '比肩_count',      # Friend
        '劫财_count',      # Rob Wealth
        '食神_count',      # Eating God
        '伤官_count',      # Hurting Officer
        '偏财_count',      # Indirect Wealth
        '正财_count',      # Direct Wealth
        '七杀_count',      # Seven Killings
        '正官_count',      # Direct Officer
        '偏印_count',      # Indirect Resource
        '正印_count'       # Direct Resource
    ]
    
    # Create target: Dominant learning style (the one with highest score)
    def get_dominant_style(row):
        scores = {
            'Visual': row['V_score'],
            'Auditory': row['A_score'],
            'Read/Write': row['R_score'],
            'Kinesthetic': row['K_score']
        }
        return max(scores, key=scores.get)
    
    df['dominant_style'] = df.apply(get_dominant_style, axis=1)
    
    print(f"\nLearning style distribution:")
    print(df['dominant_style'].value_counts())
    
    X = df[feature_columns]
    y = df['dominant_style']
    
    # Check for missing values
    if X.isnull().any().any():
        print("\nWarning: Missing values detected in features. Filling with 0...")
        X = X.fillna(0)
    
    # Split data (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\nTraining set size: {len(X_train)}")
    print(f"Test set size: {len(X_test)}")
    
    # Train Decision Tree
    print("\nTraining Decision Tree Classifier...")
    clf = DecisionTreeClassifier(
        max_depth=5,
        min_samples_split=4,
        min_samples_leaf=2,
        random_state=42
    )
    
    clf.fit(X_train, y_train)
    
    # Evaluate
    y_pred = clf.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"\nModel Accuracy: {accuracy:.2%}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # Feature importance
    print("\nFeature Importance (Top 5 Ten Gods):")
    feature_importance = sorted(
        zip(feature_columns, clf.feature_importances_),
        key=lambda x: x[1],
        reverse=True
    )
    for feature, importance in feature_importance[:5]:
        print(f"  {feature}: {importance:.3f}")
    
    # Save model
    model_path = os.path.join(os.path.dirname(__file__), 'model.joblib')
    joblib.dump(clf, model_path)
    print(f"\nModel saved to: {model_path}")
    
    # Save feature names and metadata
    metadata = {
        'feature_columns': feature_columns,
        'classes': clf.classes_.tolist()
    }
    metadata_path = os.path.join(os.path.dirname(__file__), 'model_metadata.joblib')
    joblib.dump(metadata, metadata_path)
    print(f"Metadata saved to: {metadata_path}")
    
    print("\n✓ Training complete!")

if __name__ == "__main__":
    train_model()
