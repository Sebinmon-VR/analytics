import pandas as pd
from datetime import datetime

# Remove the hard-coded file path as it's passed from app.py
def monitor_excel_file(file_path):
    """
    Monitor and display Excel file contents (for debugging purposes only).
    """
    df = pd.read_excel(file_path)
    print(f"\nUpdated at {datetime.now()}")
    print("\nFirst few rows of the data:")
    print(df.head())
    return df

def read_excel_file(file_path):
    """
    Reads an Excel file and processes it for analytics.
    
    Args:
        file_path (str): The path to the Excel file.
    Returns:
        pd.DataFrame: The processed DataFrame with additional analytics columns.
    """
    df = pd.read_excel(file_path)
    
    # Convert date columns to datetime
    if 'Start_date' in df.columns:
        df['Start_date'] = pd.to_datetime(df['Start_date'], errors='coerce')
    
    # Clean and process status columns
    status_columns = ['Status', 'Submission status', 'Order Status']
    for col in status_columns:
        if col in df.columns:
            df[col] = df[col].fillna('Not Specified')
    
    # Process priority column
    if 'priority' in df.columns:
        df['priority'] = df['priority'].fillna('Normal')
    
    return df

def get_user_analytics(df):
    """
    Calculate user-specific analytics.
    
    Args:
        df (pd.DataFrame): The input DataFrame
    Returns:
        dict: Dictionary containing various user analytics
    """
    analytics = {
        'total_users': df['Username'].nunique(),
        'tasks_per_user': df.groupby('Username').size().to_dict(),
        'priority_distribution': df['priority'].value_counts().to_dict(),
        'status_distribution': df['Status'].value_counts().to_dict(),
        'submission_status': df['Submission status'].value_counts().to_dict(),
        'order_status': df['Order Status'].value_counts().to_dict()
    }
    
    # Calculate average tasks per user
    analytics['avg_tasks_per_user'] = df.groupby('Username').size().mean()
    
    return analytics
