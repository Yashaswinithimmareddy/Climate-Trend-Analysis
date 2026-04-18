import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def analyze_trends_and_anomalies(data_path="data/cleaned_climate_data.csv", image_dir="images", output_dir="outputs"):
    """
    Computes moving averages for long term trends and uses Z-score for anomaly detection.
    """
    print("Performing Trend Analysis and Anomaly Detection...")
    df = pd.read_csv(data_path, parse_dates=['Date'])
    
    os.makedirs(image_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Trend Analysis (Yearly Moving Average)
    # Using 365 days rolling window to smooth out seasonality
    df['Temp_365d_MA'] = df['Temperature_C'].rolling(window=365).mean()
    
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Temperature_C', color='lightgrey', alpha=0.5, label='Daily Temp')
    sns.lineplot(data=df, x='Date', y='Temp_365d_MA', color='red', linewidth=2, label='1-Year Moving Avg (Trend)')
    plt.title("Long-Term Temperature Trend Analysis")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.savefig(os.path.join(image_dir, "long_term_trend.png"), bbox_inches='tight')
    plt.close()
    
    # 2. Anomaly Detection (Z-Score method)
    # Z-score = (X - Mean) / Std Dev
    # Anomalies are usually > 3 or < -3 standard deviations.
    mean_temp = df['Temperature_C'].mean()
    std_temp = df['Temperature_C'].std()
    
    df['Temp_Z_Score'] = (df['Temperature_C'] - mean_temp) / std_temp
    
    # Identify anomalies
    anomalies = df[df['Temp_Z_Score'].abs() > 3].copy()
    print(f"Detected {len(anomalies)} temperature anomalies.")
    
    # Plot anomalies
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Temperature_C', color='blue', alpha=0.5, label='Normal Temp')
    sns.scatterplot(data=anomalies, x='Date', y='Temperature_C', color='red', s=50, label='Anomaly (Extreme Heat/Cold)', zorder=5)
    plt.title("Climate Anomalies: Extreme Temperature Events")
    plt.legend()
    plt.savefig(os.path.join(image_dir, "temperature_anomalies.png"), bbox_inches='tight')
    plt.close()
    
    # Save anomalies to report
    anomalies.to_csv(os.path.join(output_dir, "detected_anomalies.csv"), index=False)
    print(f"Results saved to '{image_dir}/' and '{output_dir}/'")

if __name__ == "__main__":
    analyze_trends_and_anomalies()
