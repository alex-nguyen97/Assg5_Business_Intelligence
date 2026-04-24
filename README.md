# Assignment 5 - Business Intelligence

This project contains a data cleaning workflow for AFL-style match datasets and a Tableau workbook for downstream analysis and visualization.

## Project Overview

The project focuses on preparing three related datasets:

- `games.csv`: game-level match information.
- `players.csv`: player master data.
- `stats.csv`: player-level match statistics.

Raw files are stored in `RawData/`, cleaned outputs are saved to `TransformedData/`, and analysis is supported by `Data_transformation.twb`.

## Folder Structure

```text
Assg5/
|-- assg5_datacleaning.ipynb
|-- Data_transformation.twb
|-- README.md
|-- RawData/
|   |-- games.csv
|   |-- players.csv
|   |-- stats.csv
`-- TransformedData/
		|-- games.csv
		|-- players.csv
		`-- stats.csv
```

## Dataset Schema (Key Fields)

- `RawData/games.csv`
  - Example fields: `GameId`, `Year`, `Round`, `Date`, weather metrics, venue, attendance, home/away teams and scores.
- `RawData/players.csv`
  - Fields: `PlayerId`, `PlayerName`, `Height`, `Weight`, `Dob`, `Position`.
- `RawData/stats.csv`
  - Example fields: `GameId`, `Team`, `PlayerId`, `Disposals`, `Kicks`, `Goals`, `%Played`, `Subs`, and many other performance metrics.

## Data Cleaning Workflow

All transformation logic is implemented in `assg5_datacleaning.ipynb` using pandas:

1. Load source CSV files from `RawData/`.
2. Inspect initial records using `.head()`.
3. Check missing values across all three datasets.
4. Handle missing values in `stats_df['Subs']` by replacing `NaN` with `'-'`.
5. Check duplicates in all datasets.
6. Remove duplicates from `stats_df`.
7. Export cleaned datasets to `TransformedData/`.

## Cleaning Results

- Duplicate rows were removed from `stats.csv`.
- `stats.csv` row count changed from `128,939` (raw) to `128,801` (transformed), indicating `138` duplicate rows removed.
- Missing values in the `Subs` column were standardized using `'-'`.

## How To Run

### Option 1: Jupyter Notebook (recommended)

1. Open `assg5_datacleaning.ipynb`.
2. Ensure Python and pandas are installed.
3. Run all notebook cells from top to bottom.
4. Verify updated outputs in `TransformedData/`.

### Option 2: Convert notebook cells to script flow

Reuse the same pandas steps from the notebook in a `.py` script if needed for automation.

## Tools Used

- Python
- pandas
- Jupyter Notebook
- Tableau (`Data_transformation.twb`)

## Notes

- Keep `RawData/` unchanged as the source-of-truth input.
- Re-run the notebook whenever raw data changes to regenerate transformed files.
