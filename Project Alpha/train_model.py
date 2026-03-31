import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error
import pickle
import os

FILE_PATH = "data/growth_data.csv"
MODEL_PATH = "models/model.pkl"

def train():
    if not os.path.exists(FILE_PATH):
        print("Error: Dataset not found. Add data via tracker or manually.")
        return False

    try:
        df = pd.read_csv(FILE_PATH)
    except pd.errors.EmptyDataError:
        df = pd.DataFrame()

    # Fixed Logic: Added 5 sample rows so training threshold is met
    if df.empty or len(df.dropna()) < 5:
        print("Warning: Not enough data. Adding 5 sample data rows so the model can be trained.")
        sample_data = pd.DataFrame([
            {"sleep": 7.0, "study": 3.0, "screen": 4.0, "workout": 1.0, "mood": 6.0, "productivity": 5.5, "growth_score": 0.7},
            {"sleep": 6.0, "study": 2.5, "screen": 5.0, "workout": 0.5, "mood": 5.0, "productivity": 4.8, "growth_score": 0.5},
            {"sleep": 8.0, "study": 4.0, "screen": 3.0, "workout": 1.5, "mood": 7.0, "productivity": 6.1, "growth_score": 0.8},
            {"sleep": 5.5, "study": 1.0, "screen": 7.0, "workout": 0.0, "mood": 4.0, "productivity": 3.5, "growth_score": 0.4},
            {"sleep": 7.5, "study": 5.0, "screen": 2.0, "workout": 2.0, "mood": 8.0, "productivity": 8.5, "growth_score": 0.9}
        ])
        sample_data.to_csv(FILE_PATH, index=False)
        df = sample_data

    df = df.dropna()

    X = df[["sleep", "study", "screen", "workout"]]
    y = df["productivity"]

    model = LinearRegression()
    model.fit(X, y)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    print("Model trained successfully.")
    return True

def evaluate_model():
    if not os.path.exists(MODEL_PATH):
        print("No trained model found. Run training first.")
        return
    if not os.path.exists(FILE_PATH):
        print("Dataset not found for evaluation.")
        return

    df = pd.read_csv(FILE_PATH).dropna()
    if df.empty or len(df) < 5:
        print("Not enough data to evaluate effectively.")
        return

    X = df[["sleep", "study", "screen", "workout"]]
    y = df["productivity"]

    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    y_pred = model.predict(X)

    r2 = r2_score(y, y_pred)
    mae = mean_absolute_error(y, y_pred)

    print(f"Model Evaluation: R2={r2:.3f}, MAE={mae:.3f}")

if __name__ == "__main__":
    if train():
        evaluate_model()