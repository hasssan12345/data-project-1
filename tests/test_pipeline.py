import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import csv
from src.pipeline import extract, transform, load, run_pipeline


def test_extraction():
    records = extract("data/rentals.csv")
    assert len(records) == 7
    assert records[0]["rental_id"] == "R001"


def test_transformation():
    records = [
        {"rental_id": "A", "bike_type": "standard", "hours": "2", "hourly_rate": "8"},
        {"rental_id": "B", "bike_type": "standard", "hours": "1", "hourly_rate": "8"},
    ]
    result = transform(records)
    assert result[0]["total_revenue"] == 24.0
    assert result[0]["total_hours"] == 3.0


def test_duplicate_removal():
    records = [
        {"rental_id": "A", "bike_type": "standard", "hours": "2", "hourly_rate": "8"},
        {"rental_id": "A", "bike_type": "standard", "hours": "2", "hourly_rate": "8"},
    ]
    result = transform(records)
    assert result[0]["rentals"] == 1


def test_invalid_data():
    records = [
        {"rental_id": "A", "bike_type": "standard", "hours": "", "hourly_rate": "8"},
        {"rental_id": "B", "bike_type": "standard", "hours": "0", "hourly_rate": "8"},
    ]
    result = transform(records)
    assert result == []


def test_loading_and_complete_pipeline(tmp_path):
    output = tmp_path / "summary.csv"
    run_pipeline("data/rentals.csv", output)

    with open(output, newline="", encoding="utf-8") as file:
        result = list(csv.DictReader(file))

    assert len(result) == 2
    assert result[0]["bike_type"] == "electric"
    assert result[0]["total_revenue"] == "45.0"
    assert result[1]["bike_type"] == "standard"
    assert result[1]["total_revenue"] == "40.0"


def test_loading(tmp_path):
    output = tmp_path / "summary.csv"

    rows = [{
        "bike_type": "standard",
        "rentals": 1,
        "total_hours": 2.0,
        "total_revenue": 16.0
    }]

    load(rows, output)

    with open(output, newline="", encoding="utf-8") as file:
        result = list(csv.DictReader(file))

    assert result[0]["bike_type"] == "standard"
    assert result[0]["total_revenue"] == "16.0"
