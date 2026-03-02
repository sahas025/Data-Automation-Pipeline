import pandas as pd
import os
from datetime import datetime

input_file = os.path.join('../data/raw/sample_raw_data.csv')
clean_output = os.path.join('../data/processed/cleaned_sales_report.csv')
error_output = os.path.join('../data/processed/validation_issues.csv')

def load_dataset(file_path):
    try:
        data = pd.read_csv(file_path, encoding='unicode_escape')
        return data
    except Exception as e:
        print(f"Error loading file: {e}")
        return None

def clean_transactions(df):
    df = df.copy()
    
    df.rename(columns={'Customer ID': 'CustomerID'}, inplace=True)
    
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')
    df['Description'] = df['Description'].astype(str).str.strip()
    df['Country'] = df['Country'].astype(str).str.strip()
    df['TotalAmount'] = df['Quantity'] * df['Price']
    df = df.dropna(subset=['InvoiceDate'])
    return df

def validate_records(df):
    issues = []
    
    missing_customers = df[df['CustomerID'].isnull()]
    if not missing_customers.empty:
        missing_customers = missing_customers.copy()
        missing_customers['IssueType'] = 'Missing Customer ID'
        issues.append(missing_customers)
        
    cancellations = df[df['Quantity'] < 0]
    if not cancellations.empty:
        cancellations = cancellations.copy()
        cancellations['IssueType'] = 'Cancelled Order'
        issues.append(cancellations)
        
    zero_value = df[df['TotalAmount'] <= 0]
    if not zero_value.empty:
        zero_value = zero_value.copy()
        zero_value['IssueType'] = 'Zero or Negative Value'
        issues.append(zero_value)
        
    if issues:
        error_log = pd.concat(issues, ignore_index=True)
        error_log.to_csv(error_output, index=False)
        print(f"Found {len(error_log)} validation issues. Saved to {error_output}")
    else:
        print("No validation issues found")
        
    clean_data = df[~df['CustomerID'].isnull()]
    clean_data = clean_data[clean_data['Quantity'] > 0]
    clean_data = clean_data[clean_data['TotalAmount'] > 0]
    return clean_data

def structure_for_reporting(df):
    df = df.copy()
    df['TransactionMonth'] = df['InvoiceDate'].dt.to_period('M')
    df['TransactionYear'] = df['InvoiceDate'].dt.year
    df['IsHighValue'] = df['TotalAmount'] > 500
    columns_to_keep = [
        'Invoice', 'InvoiceDate', 'Country', 'Description', 
        'Quantity', 'Price', 'TotalAmount', 'CustomerID', 
        'TransactionMonth', 'TransactionYear', 'IsHighValue'
    ]
    final_df = df[columns_to_keep]
    return final_df

def run_pipeline():
    print("Starting Data Automation Pipeline")
    start_time = datetime.now()
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found in directory")
        return

    raw_data = load_dataset(input_file)
    
    if raw_data is not None:
        cleaned_data = clean_transactions(raw_data)
        validated_data = validate_records(cleaned_data)
        final_report = structure_for_reporting(validated_data)
        
        final_report.to_csv(clean_output, index=False)
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        print(f"Pipeline Complete. Output saved to {clean_output}")
        print(f"Processing time: {duration:.2f} seconds")
        print(final_report.head())

if __name__ == "__main__":
    run_pipeline()