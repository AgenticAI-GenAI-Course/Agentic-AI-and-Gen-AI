"""STEP 1: create the ticket history (notebook Step 1).

Run:      python step_1_create_data.py
Creates:  data/tickets.csv

The data is synthetic. In a real project, export the past tickets from your ticketing tool instead.
"""
import numpy as np
import pandas as pd

from config import DATA_FILE


def create_tickets(n=2000):
    """Return a table of n past tickets with the answer column 'sla_missed'."""
    rng = np.random.default_rng(42)     # fixed seed, so everyone gets the same data

    # The input columns: everything here is known when the ticket is opened
    tickets = pd.DataFrame({
        "category": rng.choice(["network", "database", "server", "access", "application"], size=n),
        "priority": rng.choice([1, 2, 3, 4], size=n, p=[0.10, 0.25, 0.40, 0.25]),  # 1 = most urgent
        "affected_users": rng.integers(1, 300, size=n),
        "open_tickets_in_queue": rng.integers(0, 60, size=n),
        "engineer_experience_years": rng.integers(0, 12, size=n),
        "is_weekend": rng.choice([0, 1], size=n, p=[0.75, 0.25]),
    })

    # A higher score means a higher chance of missing the SLA
    category_effect = {"network": 0.3, "database": 0.8, "server": 0.4,
                       "access": -0.9, "application": 0.0}
    score = (
        -2.6
        + tickets["category"].map(category_effect)
        + 0.055 * tickets["open_tickets_in_queue"]
        + 0.006 * tickets["affected_users"]
        - 0.18 * tickets["engineer_experience_years"]
        + 0.9 * tickets["is_weekend"]
        + 0.3 * (4 - tickets["priority"])
    )
    probability = 1 / (1 + np.exp(-score))                               # score -> 0 to 1
    tickets["sla_missed"] = (rng.random(n) < probability).astype(int)    # add randomness
    return tickets


if __name__ == "__main__":
    DATA_FILE.parent.mkdir(exist_ok=True)
    table = create_tickets()
    table.to_csv(DATA_FILE, index=False)
    print(f"Saved {len(table)} tickets to data/{DATA_FILE.name}")
