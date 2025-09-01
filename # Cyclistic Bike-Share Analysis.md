# Cyclistic Bike-Share Analysis

**Goal:** Analyze differences between riders and usertype to support marketing strategies that convert users to members.

## Project Contents
- `data/processed/Cleaned Divvy_Trips_2019_Q1.csv` – cleaned dataset used for analysis
- `notebooks/Cleaned Divvy_Trips_2019_Q1.ipynb` – end-to-end analysis & visuals
- `scripts/` – reproducible pipeline (merge → clean → EDA)
- `visualizations/` – saved charts for portfolio
- `outputs/summary_metrics.csv` – headline stats

## Data Dictionary
| Column        | Description |
|---------------|-------------|
| ride_id       | Unique ride ID (string) |
| started_at    | Start timestamp (datetime) |
| ended_at      | End timestamp (datetime) |
| ride_length   | Duration in minutes (float) |
| member_casual | Rider type: "member" or "casual" |
| date          | Date (YYYY-MM-DD) |
| month         | Month number (1–12) |
| day_of_week   | Day name |
| hour          | Hour of day (0–23) |

## How to Run
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
python scripts/Scripts~Cleaned Divvy_Trips_2019_Q1.py
python scripts/Untitled2.py