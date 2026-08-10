from pathlib import Path

from src.cars_case_study import (
    load_cars_data,
    metrics_table,
    save_price_distribution,
    train_models,
)


def test_cars_case_study_trains_and_generates_metrics(tmp_path: Path) -> None:
    frame = load_cars_data(Path("data/raw/synthetic_used_cars.csv"))
    training_payload = train_models(frame)
    table = metrics_table(training_payload)
    figure_path = save_price_distribution(frame, tmp_path / "price_distribution.png")

    assert not table.empty
    assert set(table.columns) == {"model", "accuracy", "f1", "recall"}
    assert figure_path.exists()
    assert training_payload["train_shape"][0] > 0
