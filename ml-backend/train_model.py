import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, confusion_matrix

# 1. Load Data
# We assume the data is in the sibling 'data' folder
print("Loading dataset...")
df = pd.read_csv('../data/creditcard.csv')

# 2. Preprocessing
# Scale 'Time' and 'Amount' as they are not normalized like V1-V28
print("Scaling features...")
scaler = StandardScaler()
df['scaled_amount'] = scaler.fit_transform(df['Amount'].values.reshape(-1, 1))
df['scaled_time'] = scaler.fit_transform(df['Time'].values.reshape(-1, 1))

# Drop original columns and move scaled ones to the front (optional, but clean)
df.drop(['Time', 'Amount'], axis=1, inplace=True)

# Define X (features) and y (target)
X = df.drop('Class', axis=1)
y = df['Class']

# 3. Split Data
# Stratify ensures both train and test have the same ratio of fraud/non-fraud
print("Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Handle Imbalance (SMOTE)
# CRITICAL: Apply SMOTE only on training data!
print("Applying SMOTE to training data...")
smote = SMOTE(random_state=42)
X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)

print(f"Original Train shape: {y_train.value_counts()}")
print(f"Resampled Train shape: {y_train_resampled.value_counts()}")

# 5. Train Model (XGBoost)
print("Training XGBoost model...")
model = XGBClassifier(use_label_encoder=False, eval_metric='logloss')
model.fit(X_train_resampled, y_train_resampled)

# 6. Evaluate
print("\n--- Evaluation on Test Set ---")
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# 7. Save Artifacts
print("\nSaving model and scaler...")
joblib.dump(model, 'fraud_model.pkl')
joblib.dump(scaler, 'scaler.pkl')
print("Done! Files 'fraud_model.pkl' and 'scaler.pkl' saved.")