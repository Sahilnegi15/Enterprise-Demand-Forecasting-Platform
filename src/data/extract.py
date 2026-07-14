import pandas as pd
from pathlib import Path


class DataExtractor:
    def __init__(self, data_dir="data/raw"):
        self.data_dir = Path(data_dir)

    def load_sales_data(self, filename="train.csv") -> pd.DataFrame:
        file_path = self.data_dir / filename

        if not file_path.exists():
            raise FileNotFoundError(f"{file_path} not found.")

        df = pd.read_csv(file_path)
        return df