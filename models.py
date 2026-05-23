import pandas as pd
from dataclasses import dataclass

@dataclass
class InputData:
    """
    A class to represent the input data for the comparison tool.
    
    Attributes:
    name (str): The name of the dataset.
    content (pd.DataFrame): The content of the dataset as a DataFrame.
    """

    name: str
    content: pd.DataFrame