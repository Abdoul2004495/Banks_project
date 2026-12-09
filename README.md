# ETL Project: Extracting and Processing the World's Largest Banks

## 1. Project Overview

This project implements an **ETL (Extract, Transform, Load) pipeline** using Python. It extracts the market capitalization data of the world's largest banks from a historical Wikipedia page, transforms the values into multiple currencies, and loads the processed data into a CSV file and a SQLite database.

The project follows the practical ETL workflow:

**Extract → Transform → Load → Query**

The goal is to practice building a complete data pipeline, from collecting data on the web to storing and querying structured data.

## 2. Project Objectives

- Extract the names and market capitalizations of the largest banks.
- Clean and convert market capitalization values into numeric data.
- Convert market capitalization from USD into GBP, EUR, and INR.
- Save the transformed dataset as a CSV file.
- Load the dataset into a SQLite database.
- Execute SQL queries to inspect and analyze the loaded data.
- Record the progress of the pipeline in a log file.

## 3. Technologies and Libraries

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Send HTTP requests to the source webpage |
| Beautiful Soup | Parse HTML and extract table data |
| Pandas | Manipulate and transform tabular data |
| NumPy | Perform numerical calculations and rounding |
| SQLite3 | Store and query the processed data |
| CSV | Store exchange rates and export the final dataset |
| Git and GitHub | Version control and project sharing |

## 4. Data Sources

### Bank market capitalization

The project extracts data from the archived Wikipedia page:

[**List of largest banks – Wikipedia (archived page)**](https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks)

The extraction uses the bank name and market capitalization columns from the first HTML table.

### Currency exchange rates

The exchange rates are stored locally in [`exchange_rate.csv`](exchange_rate.csv).

The rates used in this project are:

| Currency | Rate |
|---|---:|
| EUR | 0.93 |
| GBP | 0.80 |
| INR | 82.95 |

These are the values supplied in the project's exchange-rate CSV file.

## 5. Project Structure

```text
banks_project/
│
├── banks_project.py          # Main ETL pipeline
├── etl_test.py               # ETL testing / working script
├── test.py                   # HTML table inspection script
│
├── exchange_rate.csv         # Currency exchange rates
├── Largest_banks_data.csv    # Final transformed dataset
├── Banks.db                  # SQLite database
├── code_log.txt              # ETL execution log
│
├── Task_1_log_function.png
├── Task_2a_extract.png
├── Task_2b_extract.png
├── Task_2c_extract.png
├── Task_3a_transform.png
├── Task_3b_tranform.png
├── Task_4_5_save_file.png
├── Task_4_CSV.png
├── Task_6_SQL.png
├── Task_7_log_content.png
└── mc_eur_billion_4.png
```

## 6. ETL Pipeline

### Step 1: Logging

A custom `log_progress()` function records the different stages of the pipeline in `code_log.txt`, with timestamps.

[![Logging function](Task_1_log_function.png)](Task_1_log_function.png)

### Step 2: Extract

The `extract()` function:

1. Sends an HTTP request to the archived Wikipedia page using `requests`.
2. Parses the HTML response with Beautiful Soup.
3. Locates the bank table and iterates through its rows.
4. Extracts each bank's name and market capitalization.
5. Skips rows that do not contain a usable market capitalization value.
6. Returns the extracted records in a Pandas DataFrame.

**Inspecting the source webpage:**

[![Inspecting the Wikipedia table](Task_2a_extract.png)](Task_2a_extract.png)

**Extraction logic:**

[![Extraction code](Task_2b_extract.png)](Task_2b_extract.png)

**Extracted data:**

[![Extracted bank data](Task_2c_extract.png)](Task_2c_extract.png)

### Step 3: Transform

The `transform()` function reads the exchange rates from `exchange_rate.csv` and converts the USD market capitalization values into numeric values.

It then creates three additional columns:

- `MC_GBP_Billion`
- `MC_EUR_Billion`
- `MC_INR_Billion`

The converted values are rounded to two decimal places using NumPy.

[![Transformation code](Task_3a_transform.png)](Task_3a_transform.png)

**Transformed dataset:**

[![Transformed bank data](Task_3b_tranform.png)](Task_3b_tranform.png)

### Step 4: Load

The pipeline saves the transformed DataFrame in two destinations.

**CSV file:** `load_to_csv()` exports the data to `Largest_banks_data.csv`.

[![CSV output](Task_4_CSV.png)](Task_4_CSV.png)

**SQLite database:** `load_to_db()` loads the DataFrame into the `Largest_banks` table in `Banks.db`.

[![CSV and database loading functions](Task_4_5_save_file.png)](Task_4_5_save_file.png)

### Step 5: SQL Queries

After loading the data, the pipeline connects to the SQLite database and executes these SQL queries:

**1. Retrieve all records**

```sql
SELECT * FROM Largest_banks;
```

**2. Calculate the average market capitalization in GBP**

```sql
SELECT AVG(MC_GBP_Billion) FROM Largest_banks;
```

**3. Retrieve the first five bank names**

```sql
SELECT Name FROM Largest_banks LIMIT 5;
```

[![SQL query results](Task_6_SQL.png)](Task_6_SQL.png)

### Step 6: Logging the execution

The pipeline records its progress, including extraction, transformation, loading, query execution, and database connection closure.

[![ETL execution log](Task_7_log_content.png)](Task_7_log_content.png)

## 7. Results

The final output is a dataset containing the following columns:

| Column | Description |
|---|---|
| `Name` | Name of the bank |
| `MC_USD_Billion` | Market capitalization in USD billions |
| `MC_GBP_Billion` | Market capitalization in GBP billions |
| `MC_EUR_Billion` | Market capitalization in EUR billions |
| `MC_INR_Billion` | Market capitalization in INR billions |

The final CSV contains **10 bank records**.

The project also creates a SQLite database named `Banks.db`, containing a table named `Largest_banks`.

## 8. Visualization

The project includes a screenshot of the EUR market capitalization visualization.

[![Market capitalization in EUR](mc_eur_billion_4.png)](mc_eur_billion_4.png)

## 9. How to Run the Project

### Prerequisites

- Python 3
- pip

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd banks_project
```

### 2. Install the required libraries

```bash
pip install requests beautifulsoup4 pandas numpy
```

SQLite3 is included with Python, so it does not need to be installed separately.

### 3. Run the ETL pipeline

```bash
python banks_project.py
```

The script will:

- Extract bank market capitalization data.
- Transform the values into GBP, EUR, and INR.
- Generate `Largest_banks_data.csv`.
- Create or replace the `Largest_banks` table in `Banks.db`.
- Execute the SQL queries.
- Append execution details to `code_log.txt`.

Run the script from the project directory so that it can locate the CSV input file and save its output files in the expected location.

## 10. Key Concepts Practiced

Through this project, I practiced:

- Web scraping and HTML parsing.
- Extracting structured data from a webpage.
- Data cleaning and type conversion.
- Currency conversion and numerical transformation.
- Working with Pandas DataFrames.
- Exporting data to CSV.
- Creating and loading a SQLite database.
- Writing and executing SQL queries.
- Logging pipeline execution.

## 11. Author

**Abdoul Haki KOUDEKOUTO**

Aspiring Data Engineer | Python | SQL | Data Analytics

- GitHub: [YOUR_GITHUB_PROFILE](https://github.com/YOUR_GITHUB_USERNAME)
- LinkedIn: [YOUR_LINKEDIN_PROFILE](https://www.linkedin.com/in/YOUR_LINKEDIN_USERNAME/)

---

*This project was completed as part of my hands-on learning journey in Data Engineering.*
