from __future__ import annotations

import json
from pathlib import Path
import textwrap


PROJECT_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_PATH = PROJECT_ROOT / "notebooks" / "used_cars_certification_case_study.ipynb"


def markdown_cell(cell_id: str, source: str) -> dict:
    return {
        "cell_type": "markdown",
        "id": cell_id,
        "metadata": {},
        "source": [
            line + "\n"
            for line in textwrap.dedent(source).strip("\n").splitlines()
        ],
    }


def code_cell(cell_id: str, source: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "id": cell_id,
        "metadata": {},
        "outputs": [],
        "source": [
            line + "\n"
            for line in textwrap.dedent(source).strip("\n").splitlines()
        ],
    }


cells = [
    markdown_cell(
        "intro",
        """
        # Used Cars Certification Case Study

        O CSV privado do notebook original não está disponível nesta workspace. Para reconstruir o
        trabalho com honestidade, este notebook usa um dataset sintético inspirado na tarefa
        original: classificar anúncios entre `used` e `certified`.
        """,
    ),
    code_cell(
        "setup",
        """
        from pathlib import Path
        import sys

        PROJECT_ROOT = Path.cwd().resolve()
        if PROJECT_ROOT.name == "notebooks":
            PROJECT_ROOT = PROJECT_ROOT.parent

        if str(PROJECT_ROOT) not in sys.path:
            sys.path.append(str(PROJECT_ROOT))

        FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"
        FIGURES_DIR.mkdir(parents=True, exist_ok=True)
        """,
    ),
    code_cell(
        "imports",
        """
        import pandas as pd

        from src.cars_case_study import (
            load_cars_data,
            metrics_table,
            save_price_distribution,
            train_models,
        )
        """,
    ),
    code_cell(
        "load-data",
        """
        frame = load_cars_data(PROJECT_ROOT / "data" / "raw" / "synthetic_used_cars.csv")
        display(frame.head())
        display(
            pd.DataFrame(
                [
                    {
                        "rows": len(frame),
                        "certified_rate": frame["used_certified"].mean(),
                        "avg_price": frame["price"].mean(),
                    }
                ]
            ).round(3)
        )
        """,
    ),
    code_cell(
        "train",
        """
        training_payload = train_models(frame)
        metrics = metrics_table(training_payload)
        figure_path = save_price_distribution(frame, FIGURES_DIR / "used_cars_price_distribution.png")
        display(metrics.round(3))
        print({"train_shape": training_payload["train_shape"], "test_shape": training_payload["test_shape"]})
        figure_path
        """,
    ),
    markdown_cell(
        "closing",
        """
        Esta reconstrução não tenta reconstituir resultados ausentes do arquivo privado original.
        Em vez disso, transforma o tema em um estudo de caso pequeno, reproduzível e didático,
        adequado à natureza acadêmica desta coleção.
        """,
    ),
]

NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
NOTEBOOK_PATH.write_text(
    json.dumps(
        {
            "cells": cells,
            "metadata": {
                "kernelspec": {
                    "display_name": "Python 3",
                    "language": "python",
                    "name": "python3",
                },
                "language_info": {"name": "python", "version": "3.10"},
            },
            "nbformat": 4,
            "nbformat_minor": 5,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)
