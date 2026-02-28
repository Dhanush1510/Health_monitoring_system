import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Step 1: Path to dataset
csv_path = r"C:\Users\Bhurani\Documents\3RD_YEAR\3RD_SEM2\IOT_JCOMP\simulated_health_data_multiclass.csv"
print(f"Checking file path: {csv_path}")
if not os.path.exists(csv_path):
    print("CSV file not found. Please check the path.")
    exit()

# Step 2: Load the dataset
print("Loading dataset...")
data = pd.read_csv(csv_path)
print("Dataset loaded successfully.")

# Step 3: Prepare data
X = data.drop(columns=['timestamp', 'label'])
y = data['label']
print("Features and labels separated.")

# Step 4: Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
print("Data split into train and test.")

# Step 5: Train
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)
print("Model trained.")

# Step 6: Evaluate
y_pred = clf.predict(X_test)
print("Classification Report:")
print(classification_report(y_test, y_pred))

# Step 7: Save model
model_dir = os.path.join(os.path.dirname(__file__), 'model')
os.makedirs(model_dir, exist_ok=True)
model_path = os.path.join(model_dir, 'health_risk_predictor.joblib')
joblib.dump(clf, model_path)
print(f"Model saved to {model_path}")
