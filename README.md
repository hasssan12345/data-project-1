# Containerized Bike Rental ETL Pipeline

## Purpose

For this project, I built an ETL pipeline that takes bike rental data and organizes it into a summary by bike type. I used Python and Docker to make the pipeline easier to run.

## Data Source

I used a small CSV file with sample bike rental records located in `data/rentals.csv`.

## Pipeline Stages

1. **Extract:** Reads the rental data from the CSV file.
2. **Transform:** Cleans the data by removing duplicates, handling missing or invalid values, calculating rental revenue, and grouping the results by bike type.
3. **Load:** Saves the final summary as `output/rental_summary.csv`.

## Architecture

The pipeline runs inside a Docker container. It reads the input CSV file and saves the results to an output folder on my computer.

![ETL Architecture](assets/architecture.svg)

## Build

```bash
docker build -t bike-rental-etl .
```

## Run

```bash
mkdir -p output
docker run --rm -v "$(pwd)/output:/app/output" bike-rental-etl
```

## Run Tests

```bash
docker run --rm bike-rental-etl pytest -v
```

## Expected Output

After running the pipeline, the results are saved in `output/rental_summary.csv`.

```csv
bike_type,rentals,total_hours,total_revenue
electric,1,3.0,45.0
standard,3,5.0,40.0
```

## Project Structure

```text
data/
output/
src/
tests/
assets/
Dockerfile
requirements.txt
README.md
LICENSE
```