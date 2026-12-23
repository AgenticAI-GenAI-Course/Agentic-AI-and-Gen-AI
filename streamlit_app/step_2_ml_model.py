"""STEP 2: train the ML model and predict the risk (notebook Steps 2 to 5).

Run:      python step_2_ml_model.py
Needs:    data/tickets.csv
Creates:  models/sla_model.joblib
"""
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from config import DATA_FILE, MODEL_FILE

TEXT_COLUMNS = ["category"]
NUMBER_COLUMNS = ["priority", "affected_users", "open_tickets_in_queue",
                  "engineer_experience_years", "is_weekend"]


def train_model():
    """Train the model, save it to a file, and return it with its test scores."""
    tickets = pd.read_csv(DATA_FILE)
    X = tickets[TEXT_COLUMNS + NUMBER_COLUMNS]
    y = tickets["sla_missed"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    # Text becomes 0/1 columns, numbers are put on a similar scale
    prepare = ColumnTransformer([
        ("text", OneHotEncoder(handle_unknown="ignore"), TEXT_COLUMNS),
        ("numbers", StandardScaler(), NUMBER_COLUMNS),
    ])
    model = Pipeline([("prepare", prepare), ("classifier", LogisticRegression(max_iter=1000))])
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    scores = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions),
        "recall": recall_score(y_test, predictions),
    }

    MODEL_FILE.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_FILE)
    return model, scores


def load_model():
    """Load the saved model. If it does not exist yet (first start), train it."""
    if MODEL_FILE.exists():
        return joblib.load(MODEL_FILE)
    model, _ = train_model()
    return model


def predict_risk(model, ticket):
    """Return the chance of missing the SLA (0 to 1) and a risk level."""
    row = pd.DataFrame([ticket])[TEXT_COLUMNS + NUMBER_COLUMNS]
    chance = float(model.predict_proba(row)[0, 1])     # column 1 = probability of "missed"

    if chance >= 0.65:
        level = "HIGH"
    elif chance >= 0.35:
        level = "MEDIUM"
    else:
        level = "LOW"
    return chance, level


if __name__ == "__main__":
    _, test_scores = train_model()
    print(f"Saved the model to models/{MODEL_FILE.name}")
    for name, value in test_scores.items():
        print(f"{name:<10}: {value:.3f}")
