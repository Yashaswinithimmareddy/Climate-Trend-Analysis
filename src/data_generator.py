import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_climate_data(filepath="data/climate_data.csv", years=10):
    """
    Generates synthetic daily climate data reflecting real-world seasonal patterns 
    and long-term trends over a given number of years.
    """
    print(f"Generating {years} years of synthetic climate data...")
    
    np.random.seed(42)
    start_date = datetime(2014, 1, 1)
    days = years * 365
    
    dates = [start_date + timedelta(days=i) for i in range(days)]
    
    # 1. Base temperature with seasonal variation (sine wave) + long-term global warming trend
    days_array = np.arange(days)
    base_temp = 20 # Mean temp in Celsius
    seasonal_variation = 10 * np.sin((days_array / 365) * 2 * np.pi - np.pi/2) # 10C swing
    warming_trend = 0.00015 * days_array # Slow warming over time
    noise_temp = np.random.normal(0, 2.5, days) # Daily fluctuations
    
    temperature = base_temp + seasonal_variation + warming_trend + noise_temp
    
    # 2. Rainfall with seasonal spikes
    base_rainfall = 5 # base mm
    seasonal_rain = 15 * np.maximum(0, np.sin((days_array / 365) * 2 * np.pi)) # Rainy season
    noise_rain = np.random.exponential(2, days) # Sporadic heavy days
    
    rainfall = base_rainfall + seasonal_rain + noise_rain
    
    # 3. Humidity loosely inversely correlated with temperature
    humidity = 80 - 0.5 * temperature + np.random.normal(0, 5, days)
    humidity = np.clip(humidity, 20, 100) # Keep within 20% to 100%
    
    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Temperature_C': temperature,
        'Rainfall_mm': rainfall,
        'Humidity_pct': humidity
    })
    
    # Inject synthetic anomalies (Extreme heat waves or floods)
    anomaly_indices = np.random.choice(days, size=int(days*0.01), replace=False)
    df.loc[anomaly_indices, 'Temperature_C'] += np.random.uniform(7, 12, size=len(anomaly_indices))
    
    flood_indices = np.random.choice(days, size=int(days*0.005), replace=False)
    df.loc[flood_indices, 'Rainfall_mm'] += np.random.uniform(50, 100, size=len(flood_indices))
    
    # Inject some missing values (NaNs) to simulate real-world sensor failure
    missing_indices = np.random.choice(days, size=int(days*0.02), replace=False)
    df.loc[missing_indices, 'Temperature_C'] = np.nan
    df.loc[np.random.choice(days, size=int(days*0.02)), 'Rainfall_mm'] = np.nan
    
    # Save raw data
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Data successfully generated and saved to '{filepath}'")
    
if __name__ == "__main__":
    generate_climate_data()
