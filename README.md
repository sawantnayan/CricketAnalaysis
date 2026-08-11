# Cricket Performance Analytics

## Overview
Cricket Performance Analytics is a data analysis project focused on analyzing player performance using cricket match data. The project demonstrates SQL database creation, Python-based analysis and Power BI visualization.

## Objectives
- Analyze player run performance.
- Calculate total runs from the dataset.
- Compare player-level run totals.
- Store cricket performance data in a SQL database.
- Present performance metrics through a Power BI dashboard.

## Tools & Technologies
- SQL
- Python
- Pandas
- Matplotlib
- Power BI
- CSV

## Project Files
- `cricket_data.csv` – Cricket performance dataset
- `Cricket.sql` – SQL database and table definition
- `cricket_analysis.py` – Python analysis and visualization
- `Dashboard.pbix` – Power BI dashboard
- `README.md` – Project documentation

## Data Structure
The SQL table contains fields for:
- Match ID
- Player
- Team
- Runs
- Balls
- Wickets
- Strike Rate
- Opponent

## Analysis Performed

### Python
The Python workflow:
1. Loads `cricket_data.csv` using Pandas.
2. Displays the first records.
3. Calculates total runs.
4. Groups runs by player.
5. Creates a bar chart for player run comparison.

### SQL
The SQL script creates the `Cricket` database and `Cricket_Data` table with player performance fields.

### Power BI
The repository includes `Dashboard.pbix` for dashboard-based visualization of cricket performance data.

## Repository
https://github.com/sawantnayan/CricketAnalaysis
