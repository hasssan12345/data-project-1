# Containerized Bike Rental ETL Pipeline

## Purpose
This project builds a containerized ETL pipeline that summarizes bike rental data by bike type.

## Data Source
The project uses a small, fixed synthetic CSV dataset located in data/rentals.csv.

## Pipeline Stages

1. Extract: Reads rental records from the CSV file.
2. Transform: Removes duplicate rental IDs, converts numeric values, rejects missing and invalid hours, calculates revenue, and summarizes results by bike type.
3. Load: Saves the summary to output/rental_summary.csv.

## Architecture

![ETL Architecture](assets/architecture.svg)

The Python pipeline runs inside one Docker container. The input and output directories are mounted from the host.

## Build

    docker build -t bike-rental-etl .

## Run

    mkdir -p output
    docker run --rm -v "$(pwd)/output:/app/output" bike-rental-etl

## Run Tests

    docker run --rm bike-rental-etl pytest -v

## Expected Output

The output file is output/rental_summary.csv.

    bike_type,rentals,total_hours,total_revenue
    electric,1,3.0,45.0
    standard,3,5.0,40.0

## Project Structure

    data/
    output/
    src/
    tests/
    assets/
    Dockerfile
    requirements.txt
    README.md
    LICENSE

## Credits

The sample bike rental data is synthetic and was created for this educational project. The pipeline code was written for this project using Python and Docker.
