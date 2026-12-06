import numpy as np
import pandas as pd

"""
    Create a 1D NumPy array with values [1, 2, 3, 4, 5]
    Returns:
        numpy.ndarray: 1D array
    """
def create_1d_array():
    return np.array([1, 2, 3, 4, 5])

"""
    Create a 2D NumPy array with shape (3,3) of consecutive integers
    Returns:
        numpy.ndarray: 2D array
    """
def create_2d_array():
    return np.arange(1, 10).reshape(3, 3)

"""
    Perform basic array operations:
    1. Calculate mean
    2. Calculate standard deviation
    3. Find max value
    Returns:
        tuple: (mean, std_dev, max_value)
    """
def array_operations(arr):
    return (arr.mean(), arr.std(), arr.max())

"""
    Read a CSV file using Pandas
    Args:
        filepath (str): Path to CSV file
    Returns:
        pandas.DataFrame: Loaded dataframe
    """
def read_csv_file(filepath):
    return pd.read_csv(filepath)

def handle_missing_values(df):
    cleaned = df.copy()
    cleaned["Age"] = cleaned["Age"].fillna(cleaned["Age"].mean())
    cleaned["Salary"] = cleaned["Salary"].fillna(cleaned["Salary"].mean())
    return cleaned

"""
    Select specific columns and rows from DataFrame
    Returns:
        pandas.DataFrame: Selected data
    """
def select_data(df):
    return df.loc[df["Age"] > 25, ["Name", "Age"]]

"""
    Rename columns of the DataFrame
    Returns:
        pandas.DataFrame: DataFrame with renamed columns
    """
def rename_columns(df):
    return df.rename(columns={
        "Name": "Employee",
        "Age": "Years",
        "Salary": "Pay",
    })


if __name__ == "__main__":
    arr_1d = create_1d_array()
    print(arr_1d)
    print("type:", type(arr_1d))
    print("ndim:", arr_1d.ndim)

    arr_2d = create_2d_array()
    print(arr_2d)
    print("shape:", arr_2d.shape)
    print("ndim:", arr_2d.ndim)

    sample = np.array([1, 2, 3, 4, 5])
    mean, std_dev, max_value = array_operations(sample)
    print("mean:", mean)
    print("std:", std_dev)
    print("max:", max_value)

    sample_data = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", "David"],
        "Age": [25, np.nan, 30, 35],
        "Salary": [50000, 60000, np.nan, 75000],
    })
    sample_data.to_csv("sample_data.csv", index=False)

    df = read_csv_file("sample_data.csv")
    print("rows:", len(df))
    print("columns:", list(df.columns))
    print(df)

    cleaned_df = handle_missing_values(df)
    print("missing Age:", cleaned_df["Age"].isna().sum())
    print("missing Salary:", cleaned_df["Salary"].isna().sum())
    print(cleaned_df)

    selected_df = select_data(df)
    print(selected_df)

    renamed_df = rename_columns(df)
    print(list(renamed_df.columns))
    print(renamed_df)
