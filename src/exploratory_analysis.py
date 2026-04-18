import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def perform_eda(data_path="data/cleaned_climate_data.csv", image_dir="images"):
    """
    Performs Exploratory Data Analysis and generates baseline visualizations.
    """
    print("Starting Exploratory Data Analysis...")
    df = pd.read_csv(data_path, parse_dates=['Date'])
    
    os.makedirs(image_dir, exist_ok=True)
    sns.set_theme(style="darkgrid")
    
    # 1. Temperature Over Time Plot
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Temperature_C', color='coral', alpha=0.8)
    plt.title("Daily Temperature Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.savefig(os.path.join(image_dir, "temperature_trend.png"), bbox_inches='tight')
    plt.close()

    # 2. Monthly Average Rain and Temp
    df['Month'] = df['Date'].dt.month
    monthly_stats = df.groupby('Month')[['Temperature_C', 'Rainfall_mm']].mean().reset_index()
    
    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax2 = ax1.twinx()
    
    sns.barplot(data=monthly_stats, x='Month', y='Rainfall_mm', color='skyblue', alpha=0.6, ax=ax1)
    sns.lineplot(data=monthly_stats, x='Month', y='Temperature_C', color='red', marker='o', ax=ax2)
    
    ax1.set_ylabel("Average Rainfall (mm)", color='blue')
    ax2.set_ylabel("Average Temperature (°C)", color='red')
    plt.title("Monthly Seasonality: Rainfall vs Temperature")
    plt.savefig(os.path.join(image_dir, "monthly_seasonality.png"), bbox_inches='tight')
    plt.close()
    
    print(f"EDA visualizations saved to '{image_dir}/'")

if __name__ == "__main__":
    perform_eda()
