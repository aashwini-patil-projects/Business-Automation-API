import pandas as pd
import numpy as np
from typing import Dict, Any

class Analytics:
    """Service for generating data analytics and insights"""
    
    @staticmethod
    def generate_analytics(df: pd.DataFrame) -> Dict[str, Any]:
        """
        Generate comprehensive analytics for DataFrame
        
        Args:
            df: Input DataFrame
            
        Returns:
            Dictionary containing analytics summary
        """
        analytics = {
            "total_rows": Analytics._get_total_rows(df),
            "column_summary": Analytics._get_column_summary(df),
            "numeric_statistics": Analytics._get_numeric_statistics(df),
            "categorical_analysis": Analytics._get_categorical_analysis(df)
        }
        
        return analytics
    
    @staticmethod
    def _get_total_rows(df: pd.DataFrame) -> int:
        """Get total number of rows"""
        return len(df)
    
    @staticmethod
    def _get_column_summary(df: pd.DataFrame) -> Dict[str, Any]:
        """Get summary of all columns"""
        summary = {
            "total_columns": len(df.columns),
            "column_names": list(df.columns),
            "column_types": {},
            "null_counts": {},
            "null_percentages": {},
            "unique_counts": {}
        }
        
        for col in df.columns:
            summary["column_types"][col] = str(df[col].dtype)
            summary["null_counts"][col] = int(df[col].isnull().sum())
            summary["null_percentages"][col] = round(float(df[col].isnull().sum() / len(df) * 100), 2)
            summary["unique_counts"][col] = int(df[col].nunique())
        
        return summary
    
    @staticmethod
    def _get_numeric_statistics(df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
        """Get statistics for numeric columns"""
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        if not numeric_cols:
            return {}
        
        stats = {}
        for col in numeric_cols:
            stats[col] = {
                "count": int(df[col].count()),
                "mean": round(float(df[col].mean()), 2) if not df[col].isnull().all() else 0,
                "sum": round(float(df[col].sum()), 2) if not df[col].isnull().all() else 0,
                "min": round(float(df[col].min()), 2) if not df[col].isnull().all() else 0,
                "max": round(float(df[col].max()), 2) if not df[col].isnull().all() else 0,
                "median": round(float(df[col].median()), 2) if not df[col].isnull().all() else 0,
                "std": round(float(df[col].std()), 2) if not df[col].isnull().all() else 0
            }
        
        return stats
    
    @staticmethod
    def _get_categorical_analysis(df: pd.DataFrame, top_n: int = 5) -> Dict[str, Dict[str, Any]]:
        """Get top values for categorical columns"""
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        if not categorical_cols:
            return {}
        
        analysis = {}
        for col in categorical_cols:
            value_counts = df[col].value_counts().head(top_n)
            
            analysis[col] = {
                "unique_values": int(df[col].nunique()),
                "top_values": {
                    str(k): int(v) for k, v in value_counts.items()
                },
                "most_common": str(value_counts.index[0]) if len(value_counts) > 0 else None,
                "most_common_count": int(value_counts.iloc[0]) if len(value_counts) > 0 else 0
            }
        
        return analysis
    
    @staticmethod
    def generate_summary_text(analytics: Dict[str, Any]) -> str:
        """Generate human-readable summary from analytics"""
        lines = []
        lines.append("=== DATA ANALYTICS SUMMARY ===\n")
        
        # Total rows
        lines.append(f"Total Rows: {analytics['total_rows']}\n")
        
        # Column summary
        col_summary = analytics['column_summary']
        lines.append(f"Total Columns: {col_summary['total_columns']}")
        lines.append(f"Columns: {', '.join(col_summary['column_names'])}\n")
        
        # Numeric statistics
        if analytics['numeric_statistics']:
            lines.append("\n--- Numeric Column Statistics ---")
            for col, stats in analytics['numeric_statistics'].items():
                lines.append(f"\n{col}:")
                lines.append(f"  Mean: {stats['mean']}")
                lines.append(f"  Sum: {stats['sum']}")
                lines.append(f"  Min: {stats['min']}")
                lines.append(f"  Max: {stats['max']}")
                lines.append(f"  Median: {stats['median']}")
        
        # Categorical analysis
        if analytics['categorical_analysis']:
            lines.append("\n\n--- Categorical Column Analysis ---")
            for col, analysis in analytics['categorical_analysis'].items():
                lines.append(f"\n{col}:")
                lines.append(f"  Unique Values: {analysis['unique_values']}")
                lines.append(f"  Most Common: {analysis['most_common']} ({analysis['most_common_count']} occurrences)")
                lines.append(f"  Top Values: {analysis['top_values']}")
        
        return "\n".join(lines)
