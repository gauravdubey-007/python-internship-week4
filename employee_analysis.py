"""Capstone Project (Week 4, Option 1): Employee Data Analysis.

Tasks:
  1. Load the CSV using Pandas
  2. Calculate average salary and department-wise employee count
  3. Filter employees above a salary threshold
  4. Export the results to new CSV files

Expected columns: employee_id, name, department, salary, experience_years
(Use your own Kaggle employee CSV by passing its path; the columns
 'department' and 'salary' are required.)
"""

import os
import sys

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_FILE = os.path.join(BASE, "employees.csv")
DEFAULT_THRESHOLD = 60000


def load_data(path):
    df = pd.read_csv(path)
    for col in ("department", "salary"):
        if col not in df.columns:
            raise ValueError(f"Column '{col}' not found in the CSV.")
    df = df.dropna(subset=["department", "salary"])
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    return df.dropna(subset=["salary"])


def average_salary(df):
    return df["salary"].mean()


def department_count(df):
    return df["department"].value_counts()


def department_avg_salary(df):
    return df.groupby("department")["salary"].mean().round(2)


def filter_above(df, threshold):
    return df[df["salary"] > threshold].sort_values("salary", ascending=False)


def get_threshold():
    text = input(f"Enter salary threshold (press Enter for {DEFAULT_THRESHOLD}): ").strip()
    if not text:
        return DEFAULT_THRESHOLD
    try:
        return float(text)
    except ValueError:
        print(f"Invalid number. Using {DEFAULT_THRESHOLD}.")
        return DEFAULT_THRESHOLD


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE
    print("=== Employee Data Analysis ===")

    try:
        df = load_data(path)
    except FileNotFoundError:
        print(f"Error: file '{path}' not found.")
        return
    except (ValueError, pd.errors.ParserError, pd.errors.EmptyDataError) as e:
        print(f"Error reading file: {e}")
        return

    print(f"\nLoaded {len(df)} employees from {os.path.basename(path)}")
    print("\nFirst 5 rows:")
    print(df.head().to_string(index=False))

    print(f"\nAverage salary (all employees): {average_salary(df):,.2f}")

    counts = department_count(df)
    print("\nEmployees per department:")
    print(counts.to_string())

    print("\nAverage salary per department:")
    print(department_avg_salary(df).to_string())

    threshold = get_threshold()
    high = filter_above(df, threshold)
    print(f"\nEmployees with salary above {threshold:,.0f}: {len(high)}")
    if not high.empty:
        print(high.to_string(index=False))

    # Export results
    high_file = os.path.join(BASE, "high_salary_employees.csv")
    summary_file = os.path.join(BASE, "department_summary.csv")

    high.to_csv(high_file, index=False)
    summary = pd.DataFrame({
        "employee_count": counts,
        "average_salary": department_avg_salary(df),
    }).rename_axis("department").reset_index()
    summary.to_csv(summary_file, index=False)

    print("\nResults exported:")
    print(f"  - {os.path.basename(high_file)}")
    print(f"  - {os.path.basename(summary_file)}")


if __name__ == "__main__":
    main()
