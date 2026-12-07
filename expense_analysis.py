
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. DATA CLEANING FUNCTION
# --------------------------------------------------

def clean_expenses(df):

    # Work on a copy to preserve original data
    df = df.copy()

    # Remove completely duplicated records
    df = df.drop_duplicates()

    # Remove unnecessary spaces from column names
    df.columns = df.columns.str.strip()

    # Standardize category names
    df["Category"] = df["Category"].fillna("Other")
    df["Category"] = df["Category"].astype(str).str.strip().str.title()

    # Replace empty descriptions
    df["Description"] = df["Description"].fillna("Not specified")

    # Convert dates into a consistent format
    df["Date"] = pd.to_datetime(
        df["Date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    # Convert amount column into numeric values
    df["Amount"] = pd.to_numeric(
        df["Amount"],
        errors="coerce"
    )

    # Remove negative expenses
    df = df[df["Amount"].isna() | (df["Amount"] >= 0)]

    # Remove records with invalid or missing dates
    df = df.dropna(subset=["Date"])

    # Fill missing amounts with the median amount
    median_amount = np.nanmedian(df["Amount"].to_numpy()) if df["Amount"].notna().any() else np.nan
    if pd.isna(median_amount):
        median_amount = 0

    df["Amount"] = df["Amount"].fillna(median_amount)

    # Round amounts to two decimal places
    df["Amount"] = df["Amount"].round(2)

    # Remove duplicates created after standardization
    df = df.drop_duplicates()

    # Sort records by date
    df = df.sort_values("Date").reset_index(drop=True)

    # Format dates consistently
    df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")

    return df


# --------------------------------------------------
# 2. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("\n====================================")
    print("       EXPENSE DATA ANALYZER")
    print("====================================\n")

    # Create output folders if they do not exist
    os.makedirs("charts", exist_ok=True)

    # Read original dataset
    df = pd.read_csv("expenses.csv")

    print("1. ORIGINAL DATASET")
    print("-------------------")
    print(df.to_string(index=False))

    print("\n2. DATASET INFORMATION")
    print("----------------------")
    print("Number of records:", len(df))
    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:", df.duplicated().sum())

    # Clean the dataset
    clean_df = clean_expenses(df)

    # Save cleaned dataset
    clean_df.to_csv("clean.csv", index=False)

    print("\n3. CLEANED DATASET")
    print("------------------")
    print(clean_df.to_string(index=False))

    # Check cleaned data
    print("\n4. CLEANING SUMMARY")
    print("-------------------")
    print("Original records:", len(df))
    print("Cleaned records:", len(clean_df))
    print("Records removed:", len(df) - len(clean_df))
    print("Remaining missing values:", clean_df.isnull().sum().sum())
    print("Remaining duplicates:", clean_df.duplicated().sum())

    # Category-wise expense totals
    category_totals = (
        clean_df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n5. CATEGORY-WISE EXPENSE TOTALS")
    print("--------------------------------")
    print(category_totals.to_string())

    # General statistics
    print("\n6. EXPENSE STATISTICS")
    print("---------------------")
    print("Total expenses:", round(clean_df["Amount"].sum(), 2))
    print("Average expense:", round(clean_df["Amount"].mean(), 2))
    print("Maximum expense:", clean_df["Amount"].max())
    print("Minimum expense:", clean_df["Amount"].min())

    # Identify the highest spending category
    print(
        "Highest spending category:",
        category_totals.idxmax()
    )

    # --------------------------------------------------
    # 3. DATA VISUALIZATION
    # --------------------------------------------------

    plt.figure(figsize=(10, 6))

    category_totals.plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("Category-wise Expense Analysis", fontsize=15)
    plt.xlabel("Expense Category", fontsize=12)
    plt.ylabel("Total Expense Amount (INR)", fontsize=12)

    plt.xticks(rotation=35, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    # Display values above bars
    for index, value in enumerate(category_totals):
        plt.text(
            index,
            value,
            f"{value:.0f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    # Save chart
    plt.savefig(
        "charts/category_expenses.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    print("\n7. OUTPUT FILES")
    print("----------------")
    print("Cleaned dataset saved as: clean.csv")
    print("Expense chart saved as: charts/category_expenses.png")

    print("\nAnalysis completed successfully!")


# --------------------------------------------------
# 4. PROGRAM ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    main()
