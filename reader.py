import pandas as pd
from models import InputData

def read_csv(file_path):
    """
    Reads a CSV file and returns a DataFrame.

    Parameters:
    file_path (str): The path to the CSV file.

    Returns:
    InputData: An instance of InputData containing the dataset name and content.
    """
    input_data = None
    try:
        df = pd.read_csv(file_path)
        
        input_data = InputData(name=file_path, content=df)
    except Exception as e:
        print(f"An error occurred while reading the CSV file: {e}")
    
    return input_data

if __name__ == "__main__":
    # Example usage
    file_path = r"input_data\employee_attrition_v1.csv"
    input_data = read_csv(file_path)
    if input_data is not None:
        print(input_data.content.head())