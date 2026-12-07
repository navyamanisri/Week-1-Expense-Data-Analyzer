
# Expense Data Analyzer

## 1. Project Overview

Expense Data Analyzer is a Python-based data preprocessing
and exploratory data analysis project.

The project uses a fictional expense dataset to demonstrate
data cleaning, missing value handling, duplicate removal,
numerical analysis and data visualization.

## 2. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- VS Code

## 3. Project Structure

```text
Week-1-Expense-Data-Analyzer/
|
|-- expenses.csv
|-- clean.csv
|-- expense_analysis.py
|-- README.md
|-- requirements.txt
|
|-- charts/
|   |-- category_expenses.png
|
|-- tests/
|   |-- test_expenses.py
|
|-- evidence/
    |-- testing_results.png
    |-- expense_chart.png
```

## 4. Features

- Created a fictional expense dataset.
- Identified missing values.
- Removed duplicate records.
- Standardized category names.
- Converted date values into a consistent format.
- Converted expense amounts into numeric values.
- Removed negative expenses.
- Handled missing amounts using the median.
- Generated a cleaned CSV dataset.
- Calculated category-wise expense totals.
- Calculated total, average, minimum and maximum expenses.
- Generated a labelled bar chart using Matplotlib.

## 5. Data Cleaning Methods

| Issue | Cleaning Method |
|---|---|
| Missing amounts | Replaced with median |
| Missing categories | Replaced with Other |
| Missing descriptions | Replaced with Not specified |
| Duplicate records | Removed |
| Invalid dates | Removed |
| Invalid numeric values | Converted to missing values |
| Negative amounts | Removed |
| Inconsistent categories | Standardized |

## 6. Installation Instructions

Make sure Python is installed.

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## 7. Execution Instructions

Run the main program:

```bash
python expense_analysis.py
```

The program reads expenses.csv and generates:

- clean.csv
- charts/category_expenses.png

## 8. Testing

Run the test cases:

```bash
python -m unittest discover -s tests -v
```

Testing includes:

- Normal valid records.
- Duplicate records.
- Missing amounts.
- Negative amounts.
- Zero amount boundary case.
- Invalid dates.
- Missing categories.
- Empty dataset boundary case.

Testing results are available in the evidence folder.

## 9. Observations

- The original dataset contains missing values and duplicate entries.
- Data preprocessing improves dataset consistency.
- Category-wise analysis helps identify spending patterns.
- Median imputation helps retain records with missing expense amounts.
- Bar chart visualization makes category comparisons easier.

## 10. Limitations

- The dataset is fictional and relatively small.
- Median imputation may not represent the actual expense.
- Negative transactions are removed instead of being treated as refunds.
- The analysis does not predict future expenses.
- The results depend on the quality of the original input data.

## 11. Conclusion

The project demonstrates the practical application of
Python, NumPy, Pandas and Matplotlib for expense data
preprocessing and exploratory data analysis.
