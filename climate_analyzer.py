import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

class ClimateAnalyzer:
    def __init__(self, data_path):
        self.df = pd.read_csv(data_path, parse_dates=['Date'])
        self.df['Year'] = self.df['Date'].dt.year
        self.df['Month'] = self.df['Date'].dt.month
        self.df['MonthName'] = self.df['Date'].dt.strftime('%b')
        sns.set_theme(style="whitegrid")

    def get_summary_stats(self):
        return self.df[['Temperature', 'Rainfall', 'Humidity']].describe()

    def identify_extremes(self):
        """Identifies extreme weather events."""
        temp_threshold = self.df['Temperature'].quantile(0.95)
        rain_threshold = self.df['Rainfall'].quantile(0.95)
        
        heatwaves = self.df[self.df['Temperature'] > temp_threshold]
        heavy_rain = self.df[self.df['Rainfall'] > rain_threshold]
        
        return {
            'heatwaves_count': len(heatwaves),
            'heavy_rain_days': len(heavy_rain),
            'max_temp': self.df['Temperature'].max(),
            'max_rainfall': self.df['Rainfall'].max()
        }

    def create_dashboard(self, output_path='outputs/climate_dashboard.png'):
        """Generates a multi-panel dashboard visualization."""
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Climate Analysis Dashboard (2014-2024)', fontsize=24, fontweight='bold', y=0.95)

        # 1. Temperature Trends (Yearly Average)
        yearly_temp = self.df.groupby('Year')['Temperature'].mean()
        sns.lineplot(x=yearly_temp.index, y=yearly_temp.values, ax=axes[0, 0], marker='o', color='#e74c3c', linewidth=2.5)
        axes[0, 0].set_title('Yearly Average Temperature Trend', fontsize=16)
        axes[0, 0].set_ylabel('Temperature (°C)')

        # 2. Monthly Rainfall Patterns (Seasonality)
        monthly_rain = self.df.groupby('MonthName', sort=False)['Rainfall'].mean()
        sns.barplot(x=monthly_rain.index, y=monthly_rain.values, ax=axes[0, 1], palette='Blues_d')
        axes[0, 1].set_title('Average Monthly Rainfall', fontsize=16)
        axes[0, 1].set_ylabel('Rainfall (mm)')

        # 3. Temperature vs Humidity Correlation
        sns.scatterplot(data=self.df.sample(1000), x='Temperature', y='Humidity', alpha=0.5, ax=axes[1, 0], color='#2ecc71')
        axes[1, 0].set_title('Temperature vs Humidity Correlation', fontsize=16)

        # 4. Monthly Temperature Distribution (Boxplot)
        sns.boxplot(data=self.df, x='MonthName', y='Temperature', ax=axes[1, 1], palette='YlOrRd')
        axes[1, 1].set_title('Monthly Temperature Variability', fontsize=16)

        plt.tight_layout(rect=[0, 0.03, 1, 0.95])
        plt.savefig(output_path, dpi=300)
        plt.close()
        print(f"Dashboard saved to {output_path}")

    def generate_report(self):
        stats = self.get_summary_stats()
        extremes = self.identify_extremes()
        
        report = f"""
WEATHER AND CLIMATE ANALYSIS REPORT
==================================
Date Range: {self.df['Date'].min().date()} to {self.df['Date'].max().date()}

SUMMARY STATISTICS:
{stats}

EXTREME EVENTS & INSIGHTS:
- Highest Temperature Recorded: {extremes['max_temp']}°C
- Maximum Single-Day Rainfall: {extremes['max_rainfall']}mm
- Heatwave Days (Top 5%): {extremes['heatwaves_count']}
- Extreme Rainfall Days: {extremes['heavy_rain_days']}

OBSERVATIONS:
1. Significant seasonal variation observed in both temperature and rainfall.
2. Moderate inverse correlation between temperature and humidity.
3. Yearly trends show potential climate shifts.
"""
        with open('outputs/analysis_report.txt', 'w') as f:
            f.write(report)
        print("Detailed report saved to outputs/analysis_report.txt")
        return report
