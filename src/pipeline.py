import csv
from pathlib import Path


def extract(input_file):
    """Extract rental records from a CSV file."""
    with open(input_file, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def transform(records):
    """Clean rental data and calculate revenue by bike type."""
    seen = set()
    summary = {}

    for row in records:
        rental_id = row["rental_id"]

        # Remove duplicate rentals
        if rental_id in seen:
            continue
        seen.add(rental_id)

        # Convert values and reject invalid records
        try:
            hours = float(row["hours"])
            rate = float(row["hourly_rate"])
        except (ValueError, TypeError):
            continue

        bike = row["bike_type"].strip().lower()

        if not bike or hours <= 0 or rate < 0:
            continue

        revenue = hours * rate

        if bike not in summary:
            summary[bike] = {
                "bike_type": bike,
                "rentals": 0,
                "total_hours": 0,
                "total_revenue": 0
            }

        summary[bike]["rentals"] += 1
        summary[bike]["total_hours"] += hours
        summary[bike]["total_revenue"] += revenue

    # Return results in a consistent order
    results = []

    for bike in sorted(summary):
        item = summary[bike]
        results.append({
            "bike_type": bike,
            "rentals": item["rentals"],
            "total_hours": round(item["total_hours"], 2),
            "total_revenue": round(item["total_revenue"], 2)
        })

    return results


def load(records, output_file):
    """Save transformed records to a CSV file."""
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)

    fields = [
        "bike_type",
        "rentals",
        "total_hours",
        "total_revenue"
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def run_pipeline(input_file, output_file):
    """Execute the complete ETL pipeline."""
    records = extract(input_file)
    transformed = transform(records)
    load(transformed, output_file)

    print(f"Extracted {len(records)} records.")
    print(f"Transformed {len(transformed)} summary records.")
    print(f"Output saved to {output_file}")


if __name__ == "__main__":
    run_pipeline(
        "data/rentals.csv",
        "output/rental_summary.csv"
    )
