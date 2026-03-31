import os
import pickle
import pandas as pd
import sys

from tracker import initialize_file, add_entry
from train_model import train, evaluate_model

MODEL_PATH = "models/model.pkl"
DATA_PATH = "data/growth_data.csv"

def prompt_float(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Value must be >= {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"Value must be <= {max_val}")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a number.")

def ensure_model():
    if not os.path.exists(MODEL_PATH):
        print("Model not found. Training model now...")
        train()

def predict():
    ensure_model()
    if not os.path.exists(MODEL_PATH):
        print("Prediction cannot proceed without a trained model.")
        return

    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    print("\n--- Enter Data for Productivity Prediction ---")
    sleep = prompt_float("Sleep hours: ", 0, 24)
    study = prompt_float("Study hours: ", 0, 24)
    screen = prompt_float("Screen time (hours): ", 0, 24)
    workout = prompt_float("Workout hours: ", 0, 24)

    prediction = model.predict([[sleep, study, screen, workout]])
    predicted_raw = float(prediction[0])

    # Convert to 0-100 scale logically based on inputs
    predicted_value = round(predicted_raw * 10.0, 2)
    predicted_value = max(0.0, min(predicted_value, 100.0))

    print(f"\nPredicted Productivity Score: {predicted_value} (0-100)")

    if predicted_value < 50:
        print("Suggestion: Improve study time and reduce distractions.")
    else:
        print("Good performance trend. Maintain consistency.")

def show_stats():
    if not os.path.exists(DATA_PATH):
        print("No dataset found. Add entries first.")
        return

    try:
        df = pd.read_csv(DATA_PATH)
        if df.empty:
            print("Dataset is empty. Add entries first.")
            return

        print("\n--- Dataset Summary ---")
        print(df.describe().round(2))
    except Exception as e:
        print(f"Could not read data: {e}")

def main_menu():
    initialize_file()

    while True:
        print("\n=========================")
        print("    AI Growth Tracker    ")
        print("=========================")
        print("1. Add daily entry")
        print("2. Train model & Evaluate")
        print("3. Predict productivity")
        print("4. Show dataset stats")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_entry()
        elif choice == "2":
            success = train()
            if success:
                evaluate_model()
        elif choice == "3":
            predict()
        elif choice == "4":
            show_stats()
        elif choice == "5":
            print("Exiting. Keep growing!")
            sys.exit(0)
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main_menu()