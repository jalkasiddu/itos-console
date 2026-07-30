import pandas as pd

def format_stock_csv(input_filepath, output_filepath):
    # 1. Read the uploaded CSV
    df = pd.read_csv(input_filepath)
    
    # 2. Map your old column names to the exact required headers
    # Update the left side of these pairs with whatever your input file uses
    column_mapping = {
        'Ticker': 'Symbol',
        'Company': 'Company Name',
        'Industry': 'Sector',
        'Price': 'Current Price',
        'Close': 'Current Price' # Add as many variations as you need
    }
    df = df.rename(columns=column_mapping)
    
    # 3. Define the strict order required by your system
    required_columns = ['Symbol', 'Company Name', 'Sector', 'Current Price']
    
    # Ensure missing columns are added as blank to avoid breaking the tool
    for col in required_columns:
        if col not in df.columns:
            df[col] = ''
            
    # 4. Filter out any extra columns and enforce the order
    final_df = df[required_columns]
    
    # 5. Save the new, clean CSV
    final_df.to_csv(output_filepath, index=False)
    print(f"Success! Cleaned file saved to {output_filepath}")

# How to use it:
# format_stock_csv('my_messy_upload.csv', 'ready_for_upload.csv')