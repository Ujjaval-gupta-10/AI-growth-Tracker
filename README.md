# AI Growth Tracker

Welcome to your personal AI Growth Tracker! This project helps you track daily habits, calculate a growth score, and train a simple prediction model step-by-step.

The goal: keep it friendly, useful, and usable by anyone, even without machine learning experience.

## What this project does

1. Stores daily routine records in growth_data.csv.
2. Calculates a growth_score from daily behavior, scaled 0-100.
3. Trains a linear regression model to predict productivity based on inputs.
4. Provides quick suggestions based on your screen, sleep, study, and workout patterns.

## Why this is helpful

- Gives an easy way to build an automatic habit tracker.
- Lets you see how small actions connect to productivity.
- Improves with every day of new data.
- Keeps a simple CLI interface so you can use it from terminal without extra setup.

## Files

- app.py: Main menu application (add entry, train model, predict, stats).
- tracker.py: Guides input collection and growth score calculation.
- train_model.py: Trains the model and evaluates model performance.
- growth_data.csv: Records habit history (created automatically if missing).
-model.pkl: Saved trained model (generated after training).
- requirements.txt: Python dependencies.

## Setup

1. Clone the repository.
2. Install packages:

   bash
pip install -r requirements.txt


3. Run the app:

   bash
python app.py


## How to use

From the app menu:

- 1: Add a daily entry (sleep, study, screen, workout, mood, productivity).
- 2: Train the machine learning model and print evaluation (R2, MAE).
- 3: Predict productivity for new input values.
- 4: Show dataset statistics (mean, min, max, etc.).
- 5: Exit.

## Growth score formula

 growth_score uses this logic in tracker.py:
- base: study * 2 + workout * 1.5 + sleep
- penalty: screen time
- normalize this score to 0-100 and round to 2 decimals.

## Quick start example

1. Run python app.py.
2. Choose  1 , enter data (e.g., sleep=7, study=3, screen=4, workout=1, mood=6, productivity=5).
3. Choose  2 to train the model.
4. Choose  3 , enter values to get a predicted productivity.

## Notes

- If the model file is missing, the app offers to train it automatically.
- The dataset grows with each entry; model accuracy improves with real entries.
- You may delete pycache safely if you want a cleaner folder.

## Files

- app.py: User-friendly main program. Choose: add activity entry, train model, predict productivity, see stats.
- tracker.py: Core tracker logic. Handles prompt input, row saving, and health/growth score formulas.
- train_model.py: Training logic. Reads data, trains LinearRegression model, saves to 
   model.pkl, and prints evaluation metrics.
- data/growth_data.csv: Your activity history (created automatically if missing).
-  models/model.pkl : Saved prediction model (created when you train).
- requirements.txt : Required Python packages, e.g., pandas, scikit-learn.

## Requirements

- Python 3.8+
- pip install dependencies:

   bash
pip install -r requirements.txt


## Usage

1. Initialize: (the scripts auto-create data folder and CSV if missing)

   bash
python app.py
   

2. Menu operations:
   - 1: Add daily growth entry
   - 2: Train model and evaluate
   - 3: Predict productivity from input values
   - 4: Show dataset statistics
   - 5: Exit

3. Train separately (optional):

   bash
python train_model.py
```

## Growth score logic

In tracker.py,  calculate_growth_score()  computes an initial score from:
- study (weight 2)
- workout (1.5)
- sleep (1)
- screen (-1)

Then normalizes to the `0-100` range.

### Example

Input:
- sleep=7
- study=3
- screen=4
- workout=1

Output: growth score in range 0-100

## Notes

- If model is missing, app.py trains automatically.
- Garbage/temporary files (pycache) are safe to delete.
- Add real data in growth_data.csv as new entries for better predictions.

---

## Author

Made by Ujjaval Gupta

