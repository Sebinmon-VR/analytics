import pandas as pd

def get_unique_users(df):
    """
    Get a list of unique users from the DataFrame.
    
    Args:
        df (pd.DataFrame): The input DataFrame
    Returns:

        list: List of unique usernames
    """
    return df['Username'].unique().tolist()

def get_user_analytics(df ,username ):
    user= df[df['Username'] == username]
    analytics = {
        'total_tasks': len(user),
        'priority_distribution': user['priority'].value_counts().to_dict(),
        'status_distribution': user['Status'].value_counts().to_dict(),
        'submission_status': user['Submission status'].value_counts().to_dict(),
        'order_status': user['Order Status'].value_counts().to_dict(),
        'total_submissions': len(user[user['Submission status'] == 'Submitted']),
        'total_missed_submissions': len(user[user['Submission status'] == 'Missed']),
        'avg_tasks_per_week': len(user) / user['Start_date'].nunique() if user['Start_date'].nunique() > 0 else 0 ,
        'avg_tasks_per_month': len(user) / (user['Start_date'].nunique()/4) if user['Start_date'].nunique() > 0 else 0 ,
        'avg_tasks_per_day': len(user) / (user['Start_date'].nunique()/30) if user['Start_date'].nunique() > 0 else 0 ,
        'avg_completion_time': user['Completion_time'].mean() if 'Completion_time' in user.columns else None ,
        'recent_tasks': user.sort_values(by='Start_date', ascending=False).head(5).to_dict(orient='records') ,
        'performance_score': (len(user[user['Submission status'] == 'Submitted']) / len(user)) * 100 if len(user) > 0 else 0,
        'most_handled_enduser': user['Enduser'].mode()[0] if not user['Enduser'].mode().empty else None ,
        'submission_count_by_enduser': user.groupby('Enduser').size().to_dict(), 
        'received_orders_count_by_enduser': user[user['Order Status'] == 'Received'].groupby('Enduser').size().to_dict(),
    }
    return analytics

  
    


def get_overall_analytics(df):
    """
    Calculate overall analytics.
    Args:
        df (pd.DataFrame): The input DataFrame
    Returns:
        dict: Dictionary containing various overall analytics
    """
    order_received_df = df[df['Order Status'] == 'Received']  # or whatever value means "received"
    order_counts = order_received_df.groupby('Username').size()
    # Ensure BCD is datetime for comparison
    if 'BCD' in df.columns:
        df['BCD'] = pd.to_datetime(df['BCD'], errors='coerce', utc=True)

    now_utc = pd.Timestamp.now(tz='UTC')
    analytics = {
        'total_users': df['Username'].nunique(),
        'tasks_per_user': df.groupby('Username').size().to_dict(),
        'priority_distribution': df['priority'].value_counts().to_dict(),
        
        'status_distribution': df['Status'].value_counts().to_dict(),

        'submission_status': df['Submission status'].value_counts().to_dict(),
        'order_status': df['Order Status'].value_counts().to_dict(),
        
        'most_ordered_enduser': df['Enduser'].mode()[0] if not df['Enduser'].mode().empty else None,
        'submission_count_by_enduser': df.groupby('Enduser').size().to_dict(),
        'received_orders_count_by_enduser': df[df['Order Status'] == 'Received'].groupby('Enduser').size().to_dict(),
        
        
        'most_order_received_user': order_counts.idxmax() if not order_counts.empty else None,
        'most_order_received_user_count': order_counts.max() if not order_counts.empty else None,
        
        'best_performing_user_with_respect_to_submission_count': df[df['Submission status'] == 'Submitted'].groupby('Username').size().idxmax() if not df.empty else None,
        'best_performing_user_with_respect_to_submission_count_value': df[df['Submission status'] == 'Submitted'].groupby('Username').size().max() if not df.empty else None,
        'latest_task':df.sort_values(by='Start_date', ascending=False).iloc[0].to_dict() if not df.empty else None ,
        'reminders ': df[(df['Submission status'] != 'Submitted') & (df['BCD'] >= now_utc)].sort_values(by='BCD').head(5).loc[:, ['Tasks', 'BCD']].dropna(subset=['Tasks', 'BCD']).to_dict(orient='records')if not df.empty and 'Tasks' in df.columns and 'BCD' in df.columns else None,
        
        
    }
    
    
    
    return analytics
