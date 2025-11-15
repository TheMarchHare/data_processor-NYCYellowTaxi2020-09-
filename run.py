import argparse
from data_processor import DataProcessor

parser = argparse.ArgumentParser(description="Process a CSV file")
parser.add_argument("--file", type=str, default="yellow_tripdata_2025-09.parquet")

args = parser.parse_args()

processor = DataProcessor(args.file)
clean_df = processor.process()

print(clean_df.head())
