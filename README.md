# Containerized Bike Rental ETL Pipeline

## Purpose
A Dockerized ETL pipeline that summarizes synthetic bike rental data by bike type.

## Data Source
A fixed sample CSV dataset is included in data/rentals.csv.

## Pipeline Stages
1. Extract: Read rental records from CSV.
2. Transform: Remove duplicate IDs, convert numeric fields, reject invalid hours, calculate revenue, and aggregate by bike type.
3. Load: Save results to output/rental_summary.csv.

## Architecture

![ETL Architecture](assets/architecture.svg)

The pipeline runs inside one Docker container. Input and output directories are mounted from the host.

## Build
    docker build -t bike-rental-etl .

## Run
    mkdir -p output
    docker run --rm -v "$(pwd)/output:/app/output" bike-rental-etl

## Tests
    docker run --rm bike-rental-etl pytest -v

## Expected Output

    bike_type,rentals,total_hours,total_revenue
    electric,1,3.0,45.0
    standard,3,5.0,40.0

## Credits
Synthetic sample data created for this educational project. Python and Docker used for implementation.
