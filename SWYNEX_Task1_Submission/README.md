# SWYNEX Technologies – Data Analyst Internship
## Task 1: Clean Transaction Records

### 1. Project Overview
This project is a simulated retail profitability practice task. The supplied `retail-sales-raw.csv` file is treated as the original input and is preserved unchanged.

The objective is to inspect transaction records, remove exact duplicates, identify invalid or incomplete records, prepare a clean dataset, and document data-quality checks.

**Note:** This is fictional practice data, not a real client engagement.

### 2. Tools and Technologies
- Python
- Pandas
- OpenPyXL
- Visual Studio Code
- CSV and Excel files

### 3. Project Files

**Input files**
- `retail-sales-raw.csv` – original transaction dataset.
- `data-dictionary.xlsx` – field definitions and descriptions.

**Processing**
- `clean_transactions.py` – Python data-cleaning script.

**Output files**
- `output/clean_transactions.csv` – accepted, cleaned transaction records.
- `output/quarantined_transactions.csv` – records excluded from the clean output, with quarantine reasons.
- `quality_log.csv` – data-quality metrics and reconciliation results.
- `validation_results.csv` – validation test cases, expected results, observed results, and evidence.
- `validation_execution_log.txt` – validation execution evidence.

**Additional validation files**
- `validation_test_data/constraint_violation.csv` – clearly labeled synthetic test input.
- `validation_test_output/clean_transactions.csv` – clean output from the synthetic test.
- `validation_test_output/quarantined_transactions.csv` – quarantined output from the synthetic test.

### 4. Dataset Overview
The original dataset contains:
- 525 transaction rows.
- 8 original fields.

The dataset was inspected for duplicate records, invalid dates, missing unit prices, and transaction consistency.

### 5. Data-Cleaning Process

The cleaning script performs the following operations:

1. Reads the supplied raw transaction CSV.
2. Identifies and removes exact duplicate rows, keeping the first occurrence.
3. Checks repeated order IDs for conflicting records.
4. Parses dates using the strict `YYYY-MM-DD` format.
5. Quarantines records with invalid dates.
6. Quarantines records with missing `unit_price`.
7. Trims and standardizes category labels.
8. Retains valid transaction records in the clean output.
9. Calculates sales amounts for valid non-returned records.
10. Sets `sales_amount` to zero for returned records.
11. Records quality metrics and reconciliation results.

No missing prices or invalid dates are guessed or automatically imputed.

### 6. Cleaning Results

| Metric | Result |
|---|---:|
| Original input rows | 525 |
| Exact duplicate rows removed | 25 |
| Rows after deduplication | 500 |
| Invalid date rows | 10 |
| Missing unit price rows | 8 |
| Conflicting order ID rows | 0 |
| Quarantined rows | 17 |
| Accepted clean rows | 483 |
| Returned rows in clean output | 39 |
| Non-returned rows in clean output | 444 |
| Reconciliation difference | 0 |

One row appeared in both the invalid-date and missing-price categories. Therefore, the combined quarantined total is 17 rather than 18.

### 7. Sales Calculation Rules

For valid non-returned records:

`sales_amount = quantity × unit_price`

For returned records:

`sales_amount = 0`

Returned records are retained in the clean dataset rather than removed.

No currency, tax, discount, shipping, or profit assumptions have been introduced.

### 8. Validation and Testing

Three validation cases were documented:

**T01 – Normal input**
- Processed the supplied 525-row dataset.
- Removed 25 exact duplicates.
- Accepted 483 rows.
- Quarantined 17 rows.
- Reconciliation difference was zero.
- Result: PASS.

**T02 – Missing input file**
- Tested the process with a nonexistent input file.
- The script raised a clear `FileNotFoundError`.
- No clean output was generated from a missing source.
- Result: PASS.

**T03 – Constraint violation**
- Used a separate, clearly labeled synthetic three-row input.
- Retained one valid row.
- Quarantined one invalid-date row and one missing-price row.
- Recorded the quarantine reasons.
- Result: PASS.

Detailed evidence is available in `validation_results.csv` and `validation_execution_log.txt`.

### 9. Reconciliation and Quality Checks

The following checks were performed on the cleaned dataset:

- No duplicate order IDs.
- No duplicate complete rows.
- No invalid dates.
- No missing values.
- No sales calculation errors in non-returned records.
- Returned records have zero sales amounts.
- Reconciliation difference equals zero.

### 10. Assumptions and Limitations

- The dataset is fictional practice data.
- Exact duplicate rows are removed while the first copy is retained.
- Records with invalid dates or missing unit prices are quarantined.
- Conflicting order IDs would be quarantined if identified; none were found in this dataset.
- No missing values are guessed or imputed.
- No currency is inferred from the supplied data.
- Returned transactions are assigned zero sales amount for this exercise. This treatment should be confirmed before real financial reporting.
- No claims about actual business profitability are made.

### 11. Setup and Reproduction

**Requirements**
- Python 3.10 or later
- Pandas
- OpenPyXL

Install dependencies:

`python -m pip install pandas openpyxl`

Run the cleaning script from the project folder:

`python clean_transactions.py --input retail-sales-raw.csv --output-dir output`

The script generates the clean and quarantined CSV files inside `output/`.

### 12. Conclusion

The transaction-cleaning workflow successfully processed the supplied practice dataset. Exact duplicates were removed, invalid and incomplete records were quarantined, accepted records were retained, and validation checks passed.

The workflow is documented and reproducible using the supplied Python script and supporting evidence files.

**Internship:** SWYNEX Technologies – Data Analyst Internship  
**Task:** Task 1 – Clean Transaction Records
