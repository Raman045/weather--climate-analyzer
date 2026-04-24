from data_factory import generate_weather_data
from climate_analyzer import ClimateAnalyzer
import os

def main():
    print("--- Starting Weather & Climate Analyzer ---")
    
    # 1. Generate Data
    data_file = 'climate_data.csv'
    if not os.path.exists(data_file):
        generate_weather_data(data_file)
    else:
        print(f"Using existing data file: {data_file}")
        
    # 2. Analyze Data
    analyzer = ClimateAnalyzer(data_file)
    
    # 3. Create Visualizations
    analyzer.create_dashboard()
    
    # 4. Generate Report
    report = analyzer.generate_report()
    print(report)
    
    print("--- Analysis Complete! Check the 'outputs' folder for results. ---")

if __name__ == "__main__":
    main()
