import pandas as pd
from models import InputData
from reader import read_csv

def structural_comparison(input_data1: InputData, input_data2: InputData):
    """
    Compares the structure of two datasets, including column names and number of rows.
    """
    df1 = input_data1.content
    df2 = input_data2.content

    comparison_results = {}

    # Compare column names
    columns1 = set(df1.columns)
    columns2 = set(df2.columns)

    comparison_results['columns_in_file1_not_in_file2'] = columns1 - columns2
    comparison_results['columns_in_file2_not_in_file1'] = columns2 - columns1
    comparison_results['common_columns'] = columns1.intersection(columns2)

    # Compare number of rows
    comparison_results['num_rows_file1'] = len(df1)
    comparison_results['num_rows_file2'] = len(df2)
    comparison_results['num_rows_difference'] = abs(len(df1) - len(df2))

    return comparison_results

def row_value_comparison(input_data1: InputData, input_data2: InputData, id_column1: str, id_column2: str):
    # Placeholder for row value comparison logic
    pass
    # Note to self: We need to add a preliminary check about duplicate IDs - if there are duplicates, we should not proceed with the row value comparison and instead raise an error or warning.

def frequency_comparison(input_data1: InputData, input_data2: InputData):
    # Placeholder for frequency comparison logic
    pass


def compare_files(input_data1: InputData, input_data2: InputData, id_column1: str = None, id_column2: str = None):
    structural_comparison(input_data1, input_data2)
    
    if id_column1 and id_column2:
        row_value_comparison(input_data1, input_data2, id_column1, id_column2)
    
    frequency_comparison(input_data1, input_data2)


if __name__ == "__main__":
    file_path1 = r"input_data\employee_attrition_v1.csv"
    file_path2 = r"input_data\employee_attrition_v2.csv"

    input_data1 = read_csv(file_path1)
    input_data2 = read_csv(file_path2)

    if input_data1 and input_data2:
        print(structural_comparison(input_data1, input_data2))