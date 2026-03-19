import pandas as pd
import os
from typing import Dict, Any
from pathlib import Path

class Reporter:
    """Service for generating Excel reports"""
    
    @staticmethod
    def generate_excel_report(
        cleaned_df: pd.DataFrame,
        analytics: Dict[str, Any],
        cleaning_stats: Dict[str, Any],
        job_id: str,
        output_dir: str = "reports"
    ) -> str:
        """
        Generate Excel report with multiple sheets
        
        Args:
            cleaned_df: Cleaned DataFrame
            analytics: Analytics dictionary
            cleaning_stats: Cleaning statistics
            job_id: Job ID for filename
            output_dir: Output directory
            
        Returns:
            Path to generated Excel file
        """
        # Create output directory
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        # Generate filename
        filename = f"{job_id}_report.xlsx"
        filepath = os.path.join(output_dir, filename)
        
        # Create Excel writer
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            # Sheet 1: Cleaned Data
            cleaned_df.to_excel(writer, sheet_name='Cleaned Data', index=False)
            
            # Sheet 2: Summary
            summary_df = Reporter._create_summary_sheet(cleaning_stats, analytics)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            # Sheet 3: Column Details
            column_details_df = Reporter._create_column_details_sheet(analytics)
            column_details_df.to_excel(writer, sheet_name='Column Details', index=False)
            
            # Sheet 4: Numeric Statistics (if available)
            if analytics.get('numeric_statistics'):
                numeric_df = Reporter._create_numeric_stats_sheet(analytics['numeric_statistics'])
                numeric_df.to_excel(writer, sheet_name='Numeric Statistics', index=False)
            
            # Sheet 5: Categorical Analysis (if available)
            if analytics.get('categorical_analysis'):
                categorical_df = Reporter._create_categorical_sheet(analytics['categorical_analysis'])
                categorical_df.to_excel(writer, sheet_name='Categorical Analysis', index=False)
        
        return filepath
    
    @staticmethod
    def _create_summary_sheet(cleaning_stats: Dict, analytics: Dict) -> pd.DataFrame:
        """Create summary sheet with key metrics"""
        summary_data = {
            'Metric': [
                'Original Rows',
                'Empty Rows Removed',
                'Duplicates Removed',
                'Final Rows',
                'Total Columns',
                'Processing Status'
            ],
            'Value': [
                cleaning_stats.get('original_rows', 0),
                cleaning_stats.get('empty_rows_removed', 0),
                cleaning_stats.get('duplicates_removed', 0),
                cleaning_stats.get('cleaned_rows', 0),
                analytics['column_summary']['total_columns'],
                'Completed'
            ]
        }
        return pd.DataFrame(summary_data)
    
    @staticmethod
    def _create_column_details_sheet(analytics: Dict) -> pd.DataFrame:
        """Create column details sheet"""
        col_summary = analytics['column_summary']
        
        data = {
            'Column Name': col_summary['column_names'],
            'Data Type': [col_summary['column_types'][col] for col in col_summary['column_names']],
            'Null Count': [col_summary['null_counts'][col] for col in col_summary['column_names']],
            'Null %': [col_summary['null_percentages'][col] for col in col_summary['column_names']],
            'Unique Values': [col_summary['unique_counts'][col] for col in col_summary['column_names']]
        }
        
        return pd.DataFrame(data)
    
    @staticmethod
    def _create_numeric_stats_sheet(numeric_stats: Dict) -> pd.DataFrame:
        """Create numeric statistics sheet"""
        data = {
            'Column': [],
            'Count': [],
            'Mean': [],
            'Sum': [],
            'Min': [],
            'Max': [],
            'Median': [],
            'Std Dev': []
        }
        
        for col, stats in numeric_stats.items():
            data['Column'].append(col)
            data['Count'].append(stats['count'])
            data['Mean'].append(stats['mean'])
            data['Sum'].append(stats['sum'])
            data['Min'].append(stats['min'])
            data['Max'].append(stats['max'])
            data['Median'].append(stats['median'])
            data['Std Dev'].append(stats['std'])
        
        return pd.DataFrame(data)
    
    @staticmethod
    def _create_categorical_sheet(categorical_analysis: Dict) -> pd.DataFrame:
        """Create categorical analysis sheet"""
        data = {
            'Column': [],
            'Unique Values': [],
            'Most Common Value': [],
            'Most Common Count': [],
            'Top 5 Values': []
        }
        
        for col, analysis in categorical_analysis.items():
            data['Column'].append(col)
            data['Unique Values'].append(analysis['unique_values'])
            data['Most Common Value'].append(analysis['most_common'])
            data['Most Common Count'].append(analysis['most_common_count'])
            
            # Format top values as string
            top_values_str = ', '.join([f"{k}({v})" for k, v in analysis['top_values'].items()])
            data['Top 5 Values'].append(top_values_str)
        
        return pd.DataFrame(data)
