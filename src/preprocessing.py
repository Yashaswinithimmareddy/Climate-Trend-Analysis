import pandas as pd
import os

def clean_data(input_path="data/climate_data.csv", output_path="data/cleaned_climate_data.csv"):
    """
    Reads raw climate data, handles missing values through interpolation, 
    and saves the cleaned dataset.
    """
    print("Loading data for preprocessing...")
    df = pd.parse_dates=['Date']
    df = pd.read_csv(input_path, parse_dates=['Date'])
    
    print(f"Initial missing values:\n{df.isnull().sum()}")
    
    # 1. Sort by Date just in case
    df = df.sort_values(by='Date').reset_index(drop=True)
    
    # 2. Impute Missing Values
    # Since climate data is continuous (time-series), linear interpolation is ideal
    df['Temperature_C'] = df['Temperature_C'].interpolate(method='linear')
    df['Rainfall_mm'] = df['Rainfall_mm'].interpolate(method='linear')
    df['Humidity_pct'] = df['Humidity_pct'].interpolate(method='linear')
    
    # Fill any remaining NaNs at the edges with forward/backward fill
    df.bfill(inplace=True)
    df.ffill(inplace=True)
    
    print(f"Missing values after cleaning:\n{df.isnull().sum()}")
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to '{output_path}'")

    return df

if __name__ == "__main__":
    clean_data()
