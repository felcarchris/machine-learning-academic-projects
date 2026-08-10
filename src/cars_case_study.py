from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def load_cars_data(csv_path: str | Path) -> pd.DataFrame:
    return pd.read_csv(csv_path)


def build_preprocessor(frame: pd.DataFrame) -> ColumnTransformer:
    numeric_features = ["price", "mileage_km", "vehicle_age_years", "dealer_rating"]
    categorical_features = ["fuel_type", "brand_tier"]

    return ColumnTransformer(
        transformers=[
            (
                "numeric",
                Pipeline([("scaler", StandardScaler())]),
                numeric_features,
            ),
            (
                "categorical",
                Pipeline([("encoder", OneHotEncoder(handle_unknown="ignore"))]),
                categorical_features,
            ),
        ]
    )


def train_models(frame: pd.DataFrame) -> dict[str, object]:
    X = frame.drop(columns=["used_certified"])
    y = frame["used_certified"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    preprocessor = build_preprocessor(frame)
    models = {
        "logistic_regression": LogisticRegression(max_iter=1000, random_state=42),
        "random_forest": RandomForestClassifier(
            n_estimators=250,
            random_state=42,
            class_weight="balanced",
            n_jobs=1,
        ),
    }

    results: dict[str, object] = {}
    for name, estimator in models.items():
        pipeline = Pipeline(
            [("preprocessor", preprocessor), ("model", estimator)]
        )
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
        results[name] = {
            "pipeline": pipeline,
            "accuracy": accuracy_score(y_test, predictions),
            "f1": f1_score(y_test, predictions),
            "recall": recall_score(y_test, predictions),
            "classification_report": classification_report(y_test, predictions, output_dict=True),
        }

    return {
        "results": results,
        "train_shape": X_train.shape,
        "test_shape": X_test.shape,
    }


def metrics_table(training_payload: dict[str, object]) -> pd.DataFrame:
    rows = []
    for name, payload in training_payload["results"].items():
        rows.append(
            {
                "model": name,
                "accuracy": payload["accuracy"],
                "f1": payload["f1"],
                "recall": payload["recall"],
            }
        )
    return pd.DataFrame(rows).sort_values(["f1", "recall"], ascending=False).reset_index(drop=True)


def save_price_distribution(frame: pd.DataFrame, output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    for label, color in [(0, "#2b6cb0"), (1, "#c53030")]:
        subset = frame.loc[frame["used_certified"] == label, "price"]
        ax.hist(subset, bins=20, alpha=0.6, label=f"class {label}", color=color)
    ax.set_title("Price distribution by certification status")
    ax.set_xlabel("Price")
    ax.set_ylabel("Count")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return path
