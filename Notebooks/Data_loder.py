import pandas as pd
from pathlib import Path


def load_csv():
    project_root=Path(__file__).parent.parent
    file_Path=project_root/"DATA"/"Raw_DATA"/"messy_customer_sales_data.csv"
    df=pd.read_csv(file_Path)
    return df

