"""
CSV Statistics Calculator.

Reads a CSV file and calculates the mean and median
of a specified numeric column.
"""

import pandas as pd


def calculate_statistics(
    file_path: str,
    column_name: str
) -> tuple[float, float]:
    """
    Calculate mean and median of a CSV column.

    Args:
        file_path: Path to the CSV file.
        column_name: Name of the column to analyze.

    Returns:
        A tuple containing mean and median values.

    Raises:
        FileNotFoundError: If the CSV file does not exist.
        ValueError: If the column is missing or has no
            valid numeric values.
    """
    df = pd.read_csv(file_path)

    if column_name not in df.columns:
        raise ValueError(
            f"Column '{column_name}' not found."
        )

    numeric_data = pd.to_numeric(
        df[column_name],
        errors="coerce"
    ).dropna()

    if numeric_data.empty:
        raise ValueError(
            f"Column '{column_name}' has no valid numeric data."
        )

    mean_value = float(numeric_data.mean())
    median_value = float(numeric_data.median())

    return mean_value, median_value


def main() -> None:
    """Run the CSV statistics calculator."""
    file_path = "data/students.csv"
    column_name = "marks"

    try:
        mean, median = calculate_statistics(
            file_path,
            column_name
        )

        print("Mean:", mean)
        print("Median:", median)

    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
