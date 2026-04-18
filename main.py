import os
from src.data_generator import generate_climate_data
from src.preprocessing import clean_data
from src.exploratory_analysis import perform_eda
from src.trend_anomaly import analyze_trends_and_anomalies
from src.forecasting import forecast_climate

def main():
    print("=" * 50)
    print("Starting Climate Trend Analyzer Pipeline")
    print("=" * 50)
    
    # Define paths
    raw_data_path = "data/climate_data.csv"
    clean_data_path = "data/cleaned_climate_data.csv"
    
    # Step 1: Generate Synthetic Data (10 years)
    print("\n--- PHASE 1: Data Generation ---")
    generate_climate_data(filepath=raw_data_path, years=10)
    
    # Step 2: Clean and Preprocess Data
    print("\n--- PHASE 2: Data Preprocessing ---")
    clean_data(input_path=raw_data_path, output_path=clean_data_path)
    
    # Step 3: Exploratory Data Analysis
    print("\n--- PHASE 3: Exploratory Data Analysis ---")
    perform_eda(data_path=clean_data_path, image_dir="images")
    
    # Step 4: Trend and Anomaly Detection
    print("\n--- PHASE 4: Trend & Anomaly Detection ---")
    analyze_trends_and_anomalies(data_path=clean_data_path, image_dir="images", output_dir="outputs")
    
    # Step 5: Forecasting
    print("\n--- PHASE 5: Climate Forecasting ---")
    forecast_climate(data_path=clean_data_path, image_dir="images", output_dir="outputs")
    
    print("\n" + "=" * 50)
    print("Pipeline Execution Completed Successfully!")
    print("Check the 'data/', 'images/', and 'outputs/' folders for generated artifacts.")
    print("=" * 50)

if __name__ == "__main__":
    main()
