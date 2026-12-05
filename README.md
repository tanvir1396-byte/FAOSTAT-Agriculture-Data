# FAOSTAT Agriculture Data Engineering Pipeline

An end-to-end data engineering project that processes FAOSTAT agricultural production data using **Python, Pandas, SQL, and Google BigQuery**, following the **Medallion Architecture (Bronze, Silver, and Gold)**.

The project focuses on data ingestion, cleaning, transformation, validation, and analytical data preparation.

## Project Architecture

This project follows a three-layer data architecture to improve data quality, maintainability, and analytical usability.

### 1. Bronze Layer – Raw Data Ingestion

- Ingests 6 FAOSTAT CSV files using Python and Pandas.
- Reads CSV files from a configurable local directory.
- Standardizes column names by replacing special characters.
- Uploads raw datasets into Google BigQuery.
- Uses `if_exists='replace'` for full-refresh loading.

**Technology:** Python, Pandas, Pandas-Gbq.

### 2. Silver Layer – Data Cleaning and Standardization

The Silver Layer prepares raw datasets for reliable analysis.

Key transformations:

- Casts annual production columns (Y2019–Y2023) to `FLOAT64` in both Production and NOFLAG fact tables.
- Preserves annual flag codes (Y2019F–Y2023F) in the main Production fact table.
- Removes unnecessary whitespace from descriptions.
- Standardizes Area names using uppercase formatting.
- Standardizes Element descriptions using lowercase formatting.
- Handles missing Area names using `COALESCE` with `UNKNOWN`.
- Uses `DISTINCT` to create cleaned lookup tables.

**Silver Layer tables:**
- Production fact table
- NOFLAG fact table
- Area Codes dimension table
- Elements dimension table
- Flags dimension table
- Item Codes dimension table

**Technology:** Google BigQuery SQL.

### 3. Gold Layer – Analytical Transformation

The Gold Layer creates analytical tables from the cleaned Silver data.

Key transformations:

- Converts annual columns (Y2019–Y2023) and their corresponding flag columns into a long-format structure using `UNPIVOT`.
- Extracts year values into a separate `year` column.
- Joins Area, Element, Item, and Flag dimension tables with production data.
- Includes flag descriptions for the corresponding production records.
- Creates Canada-specific production aggregations by Area, Item, Year, and Unit.
- Filters production records before calculating production rankings.
- Uses the `RANK()` window function to rank production across areas and items, partitioned by Unit.
- Creates a clustered analytical table using `CLUSTER BY Area, Item`.
- Reuses the transformed time-series table instead of repeating the UNPIVOT operation.

**Technology:** Google BigQuery SQL.

## Dataset

**Source:** FAOSTAT – Food and Agriculture Organization of the United Nations (FAO).

- [FAOSTAT Official Data Portal](https://www.fao.org/faostat/en/#data)
- [Crops and Livestock Products – Production Dataset](https://www.fao.org/faostat/en/#data/QCL)

The project uses 6 CSV datasets related to agricultural production, including production records and supporting lookup data.

The production dataset contains annual values from 2019 to 2023, along with associated flag codes.

Download the required CSV files from the official FAOSTAT data portal and place them in the local `raw_data/` directory.

## Technology Stack

- Python
- Pandas
- Pandas-Gbq
- Google BigQuery
- SQL
- Git and GitHub

## Project Structure

```text
FAOSTAT-Agriculture-Data/
│
├── raw_data/                 # Local CSV files (not tracked by Git)
│
├── README.md
├── bronze_layer.py
├── config.example.py
├── silver_layer.sql
├── gold_layer.sql
├── requirements.txt
└── .gitignore
```

## Configuration

Create a local `config.py` file using the provided `config.example.py` template.

Update the Google Cloud project ID in your local configuration.

Example configuration:

```python
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

csv_file = os.path.join(BASE_DIR, 'raw_data')
os.makedirs(csv_file, exist_ok=True)

project_id = 'YOUR_GOOGLE_CLOUD_PROJECT_ID'

dataset_name = 'Bronze_FAOSTAT_Agriculture_Data'
```

The local `config.py` file and raw CSV files are excluded from Git tracking.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/tanvir1396-byte/FAOSTAT-Agriculture-Data.git

cd FAOSTAT-Agriculture-Data
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Google Cloud Authentication

Authenticate using Google Cloud Application Default Credentials:

```bash
gcloud auth application-default login
```

Make sure the authenticated Google account has the required BigQuery permissions.

### 4. Prepare the project

- Create `config.py` from `config.example.py`.
- Update the Google Cloud project ID.
- Download the required 6 FAOSTAT CSV files from the official data portal.
- Place the CSV files in the local `raw_data/` directory.

## Pipeline Execution

Execute the pipeline in the following order:

**Step 1: Bronze Layer**

Run the Python ingestion script:

```bash
python bronze_layer.py
```

**Step 2: Silver Layer**

Open and execute `silver_layer.sql` in the Google BigQuery SQL Editor.

**Step 3: Gold Layer**

Open and execute `gold_layer.sql` in the Google BigQuery SQL Editor.

## Data Validation Results

The following validations were performed in Google BigQuery after executing the pipeline.

| Validation | Result |
|---|---:|
| Gold time-series records | 356,530 |
| Non-null annual production values | 350,013 |
| NULL production values | 6,517 |
| Records with matching flag descriptions | 356,530 |
| Distinct years | 5 |
| Year range | 2019–2023 |
| Canada aggregation rows | 599 |
| Non-Canada rows in Canada aggregation | 0 |
| Top performance ranking rows | 27,719 |
| NULL total production values in ranking | 0 |
| NULL ranking values | 0 |

Additional validation checks confirmed:

- `Area_Code`, `Element_Code`, and `Item_Code` are unique in their respective lookup tables.
- All Gold time-series records have matching flag descriptions.
- All NULL production value records retain their corresponding flag codes and descriptions.
- The Silver layer contains 350,013 non-null annual production values, matching the number of non-null values in the Gold layer.
- The top performance ranking table contains no NULL production totals or rank values.
- Production rankings start from rank 1 within each Unit.

## Key Project Outcomes

- Built a three-layer data pipeline using the Medallion Architecture.
- Ingested 6 raw CSV datasets into BigQuery.
- Standardized production data and supporting lookup tables.
- Converted wide annual data into a long-format time-series structure.
- Integrated dimension and flag lookup tables with production data.
- Created Canada-specific annual production aggregations.
- Developed production rankings using SQL window functions.
- Improved analytical query organization through BigQuery clustering.

## Key Analytical Findings

- The Gold time-series table contains 356,530 records across five years (2019–2023).
- A total of 350,013 records contain non-null production values, while 6,517 records retain flag information despite having NULL production values.
- Canada-specific production aggregation generated 599 records.
- Production rankings were calculated across 27,719 Area–Item–Unit groups, partitioned by Unit.
- The ranking dataset contains two production units: `1000 No` and `t`.