import pandas as pd
import os

FILE_PATH = "data/growth_data.csv"

def initialize_file():
    os.makedirs("data", exist_ok=True)

    if not os.path.isfile(FILE_PATH):
        df = pd.DataFrame(columns=[
            "sleep", "study", "screen", "workout", "mood", "productivity", "growth_score"
        ])
        df.to_csv(FILE_PATH, index=False)

def calculate_growth_score(sleep, study, screen, workout):
    raw_score = (study * 2) + (workout * 1.5) + sleep - screen
    # Normalize into 0-100 range (raw ~0-20 expected)
    score_100 = (raw_score / 20) * 100
    return round(max(0, min(score_100, 100)), 2)

def detect_patterns(sleep, screen, study):
    messages = []

    if screen > 6:
        messages.append("High screen time detected. Consider reducing usage.")
    if sleep < 5:
        messages.append("Low sleep detected. Risk of burnout.")
    if study >= 4:
        messages.append("Good study consistency.")

    return messages

def prompt_float_safe(prompt_text):
    while True:
        try:
            return float(input(prompt_text))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def add_entry():
    print("\n--- Add Daily Entry ---")
    sleep = prompt_float_safe("Sleep hours: ")
    study = prompt_float_safe("Study hours: ")
    screen = prompt_float_safe("Screen time (hours): ")
    workout = prompt_float_safe("Workout (hours): ")
    mood = prompt_float_safe("Mood (1-10): ")
    productivity = prompt_float_safe("Productivity (1-10): ")

    growth_score = calculate_growth_score(sleep, study, screen, workout)

    new_data = pd.DataFrame([{
        "sleep": sleep,
        "study": study,
        "screen": screen,
        "workout": workout,
        "mood": mood,
        "productivity": productivity,
        "growth_score": growth_score
    }])

    # Safely load and concatenate
    try:
        df = pd.read_csv(FILE_PATH)
        if df.empty and len(df.columns) == 0:
            df = pd.DataFrame(columns=new_data.columns)
    except pd.errors.EmptyDataError:
        df = pd.DataFrame(columns=new_data.columns)

    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(FILE_PATH, index=False)

    print("\nEntry saved successfully.")
    print(f"Growth Score: {growth_score}")

    patterns = detect_patterns(sleep, screen, study)
    for p in patterns:
        print("-", p)

if __name__ == "__main__":
    initialize_file()
    add_entry()