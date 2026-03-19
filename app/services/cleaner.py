import pandas as pd
import numpy as np
from typing import Dict, Tuple

class DataCleaner:
    """Service for cleaning and standardizing CSV data"""
    
    @staticmethod
    def clean_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict]:
        """
        Clean DataFrame and return cleaned data with statistics
        
        Args:
            df: Input DataFrame
            
        Returns:
            Tuple of (cleaned_df, stats_dict)
        """
        stats = {
            "original_rows": len(df),
            "original_columns": len(df.columns),
            "empty_rows_removed": 0,
            "duplicates_removed": 0,
            "cleaned_rows": 0,
            "columns_standardized": list(df.columns)
        }
        
        # Remove empty rows
        df, empty_removed = DataCleaner._remove_empty_rows(df)
        stats["empty_rows_removed"] = empty_removed
        
        # Remove duplicates
        df, duplicates_removed = DataCleaner._remove_duplicates(df)
        stats["duplicates_removed"] = duplicates_removed
        
        # Trim spaces
        df = DataCleaner._trim_spaces(df)
        
        # Standardize column names
        df = DataCleaner._standardize_columns(df)
        stats["columns_standardized"] = list(df.columns)
        
        # Convert numeric columns
        df = DataCleaner._convert_numeric_columns(df)
        
        stats["cleaned_rows"] = len(df)
        
        return df, stats
    
    @staticmethod
    def _remove_empty_rows(df: pd.DataFrame) -> Tuple[pd.DataFrame, int]:
        """Remove rows that are completely empty"""
        original_count = len(df)
        df = df.dropna(how='all')
        df = df.reset_index(drop=True)
        removed = original_count - len(df)
        return df, removed
    
    @staticmethod
    def _remove_duplicates(df: pd.DataFrame) -> Tuple[pd.DataFrame, int]:
        """Remove duplicate rows"""
        original_count = len(df)
        df = df.drop_duplicates()
        df = df.reset_index(drop=True)
        removed = original_count - len(df)
        return df, removed
    
    @staticmethod
    def _trim_spaces(df: pd.DataFrame) -> pd.DataFrame:
        """Trim leading/trailing spaces from string columns"""
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
        return df
    
    @staticmethod
    def _standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
        """Standardize column names to lowercase and replace spaces with underscores"""
        df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('[^a-z0-9_]', '', regex=True)
        return df
    
    @staticmethod
    def _convert_numeric_columns(df: pd.DataFrame) -> pd.DataFrame:
        """Convert columns to numeric where possible"""
        for col in df.columns:
            if df[col].dtype == 'object':
                try:
                    df[col] = pd.to_numeric(df[col], errors='ignore')
                except:
                    pass
        return df
    
    @staticmethod
    def get_data_summary(df: pd.DataFrame) -> Dict:
        """Generate summary statistics for the DataFrame"""
        summary = {
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "column_names": list(df.columns),
            "column_types": df.dtypes.astype(str).to_dict(),
            "null_counts": df.isnull().sum().to_dict(),
            "null_percentages": (df.isnull().sum() / len(df) * 100).round(2).to_dict(),
            "memory_usage_mb": round(df.memory_usage(deep=True).sum() / 1024 / 1024, 2)
        }
        
        # Add numeric column statistics
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if numeric_cols:
            summary["numeric_summary"] = df[numeric_cols].describe().to_dict()
        
        return summary
