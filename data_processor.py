from __future__ import annotations
import pandas as pd
import logging
from typing import Optional

df = pd.read_parquet("yellow_tripdata_2025-09.parquet", engine="pyarrow")
print(df)

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")

class DataProcessor:
    def __init__(self, filepath: str):
        self.filepath: str = filepath
        self.data: Optional[pd.DataFrame] = None

    def load_data(self) -> pd.DataFrame:
        logging.info(f"Loading CSV: {self.filepath}")
        self.data = pd.read_parquet(self.filepath)
        logging.info(f"Loaded {len(self.data)} rows")
        return self.data

    def clean_nulls(self) -> pd.DataFrame:
        if self.data is None:
            raise ValueError("No data loaded yet")

        before = len(self.data)
        self.data = self.data.dropna()
        after = len(self.data)

        logging.info(f"Removed {before - after} rows containing null values")
        return self.data

    def process(self) -> pd.DataFrame:
        self.load_data()
        self.clean_nulls()
        logging.info("Processing complete")
        return self.data
