import pandas as pd
from typing import Dict

class CSVService:
    @staticmethod
    def clean_data(df: pd.DataFrame) -> pd.DataFrame:
        df = df.dropna(how='all')
        df = df.fillna('')
        df.columns = df.columns.str.strip()
        return df

    @staticmethod
    def remove_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
        initial_count = len(df)
        df = df.drop_duplicates()
        duplicates_removed = initial_count - len(df)
        return df, duplicates_removed

    @staticmethod
    def generate_analytics(df: pd.DataFrame) -> Dict:
        return {
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "columns": df.columns.tolist(),
            "numeric_summary": df.describe().to_dict() if not df.select_dtypes(include='number').empty else {},
            "null_counts": df.isnull().sum().to_dict()
        }

    @staticmethod
    def create_report(df: pd.DataFrame, analytics: Dict, output_path: str):
        with open(output_path, 'w') as f:
            f.write("=== DATA PROCESSING REPORT ===\n\n")
            f.write(f"Total Rows: {analytics['total_rows']}\n")
            f.write(f"Total Columns: {analytics['total_columns']}\n")
            f.write(f"Columns: {', '.join(analytics['columns'])}\n\n")
            f.write("=== CLEANED DATA (First 10 rows) ===\n")
            f.write(df.head(10).to_string())
        
        csv_path = output_path.replace('.txt', '.csv')
        df.to_csv(csv_path, index=False)
        return output_path
