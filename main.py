# main.py

import sys
import logging
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt
import requests
from api_client import fetch_electricity_data

# Configure basic logging for troubleshooting
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')


def get_date_input(prompt: str) -> str:
    """
    Prompts user for a date input and validates the format.
    
    Args:
        prompt (str): The prompt message to display
    
    Returns:
        str: Valid date string in format YYYY-MM-DD
    """
    while True:
        date_str = input(prompt)
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-01-15)")


def display_data_table(data: list) -> None:
    """
    Displays the fetched data as a formatted table using pandas.
    
    Args:
        data (list): List of data records from API
    """
    if not data or len(data) == 0:
        print("No data to display.")
        return
    
    try:
        # Convert list of dictionaries to DataFrame
        df = pd.DataFrame(data)
        
        # Display the table
        print("\n" + "="*70)
        print("ELECTRICITY CONSUMPTION DATA - FINLAND")
        print("="*70)
        print(df.to_string(index=False))
        print("="*70 + "\n")
    except Exception as e:
        print(f"Error displaying data table: {e}")
        # Fallback: print raw data
        print("Raw data:", data[:5])


def visualize_data(data: list) -> None:
    """
    Creates a line chart visualization of electricity consumption.
    
    Args:
        data (list): List of data records from API
    """
    if not data or len(data) == 0:
        print("No data to visualize.")
        return
    
    try:
        df = pd.DataFrame(data)
        
        # Check for common column names in Fingrid API response
        time_col = None
        value_col = None
        
        for col in df.columns:
            if col.lower() in ['time', 'start_time', 'timestamp', 'date']:
                time_col = col
            if col.lower() in ['value', 'consumption', 'mw', 'amount']:
                value_col = col
        
        if not time_col or not value_col:
            print(f"Warning: Could not identify time and value columns.")
            print(f"Available columns: {df.columns.tolist()}")
            return
        
        # Convert time column to datetime
        df[time_col] = pd.to_datetime(df[time_col])
        df = df.sort_values(time_col)
        
        # Create the visualization
        plt.figure(figsize=(14, 7))
        plt.plot(df[time_col], df[value_col], marker='o', linestyle='-', linewidth=2, markersize=3)
        plt.xlabel('Date and Time', fontsize=12)
        plt.ylabel('Electricity Consumption (MW)', fontsize=12)
        plt.title('Finland Electricity Consumption Over Time', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.grid(True, alpha=0.3)
        plt.show()
        
    except Exception as e:
        print(f"Error creating visualization: {e}")


def calculate_statistics(data: list) -> None:
    """
    Calculates and displays basic statistics about the electricity consumption.
    
    Args:
        data (list): List of data records from API
    """
    if not data or len(data) == 0:
        print("No data to analyze.")
        return
    
    try:
        df = pd.DataFrame(data)
        
        # Find the value column
        value_col = None
        for col in df.columns:
            if col.lower() in ['value', 'consumption', 'mw', 'amount']:
                value_col = col
                break
        
        if not value_col:
            print(f"Warning: Could not identify consumption value column.")
            print(f"Available columns: {df.columns.tolist()}")
            return
        
        # Convert to numeric (in case it's stored as string)
        df[value_col] = pd.to_numeric(df[value_col], errors='coerce')
        
        # Calculate statistics
        avg_consumption = df[value_col].mean()
        max_consumption = df[value_col].max()
        min_consumption = df[value_col].min()
        total_consumption = df[value_col].sum()
        
        print("\n" + "="*70)
        print("ELECTRICITY CONSUMPTION STATISTICS")
        print("="*70)
        print(f"Total Consumption (MWh):    {total_consumption:,.2f}")
        print(f"Average Consumption (MW):   {avg_consumption:,.2f}")
        print(f"Maximum Consumption (MW):   {max_consumption:,.2f}")
        print(f"Minimum Consumption (MW):   {min_consumption:,.2f}")
        print(f"Total Data Points:          {len(df)}")
        print("="*70 + "\n")
    except Exception as e:
        print(f"Error calculating statistics: {e}")


def main():
    """
    Main program flow for the Fingrid Energy App.
    """
    print("\n" + "="*60)
    print("Welcome to Fingrid Energy Data Analyzer")
    print("="*60 + "\n")
    
    try:
        # Get user inputs
        start_date = get_date_input("Enter start date (YYYY-MM-DD): ")
        end_date = get_date_input("Enter end date (YYYY-MM-DD): ")

        # Validate that end_date is after start_date
        if datetime.strptime(end_date, "%Y-%m-%d") < datetime.strptime(start_date, "%Y-%m-%d"):
            print("Error: End date must be after start date.")
            sys.exit(1)

        print("\nFetching data from Fingrid API...")
        data = fetch_electricity_data(start_date, end_date)

        if data is None:
            print("Failed to retrieve data. Ensure FINGRID_API_KEY is set in your .env or environment, or set API_KEY in api_client.py, then try again.")
            sys.exit(1)

        # Display the data
        display_data_table(data)

        # Calculate and show statistics
        calculate_statistics(data)

        # Ask user if they want to visualize the data
        visualize = input("Would you like to visualize the data? (yes/no): ").strip().lower()
        if visualize in ['yes', 'y']:
            visualize_data(data)

        print("Thank you for using Fingrid Energy Data Analyzer!")

    except requests.exceptions.ConnectionError:
        logging.error("Network error: unable to connect to Fingrid API. Check your internet connection and try again.")
        sys.exit(2)
    except requests.exceptions.Timeout:
        logging.error("Request timed out while contacting Fingrid API. Try again later.")
        sys.exit(3)
    except ValueError as ve:
        logging.error(f"Invalid input: {ve}")
        sys.exit(4)
    except KeyboardInterrupt:
        logging.info("Operation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        logging.exception("An unexpected error occurred. See details above.")
        sys.exit(99)


if __name__ == "__main__":
    main()
