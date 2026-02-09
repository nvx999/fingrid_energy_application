# api_client.py

import os
import requests
from datetime import datetime
from dotenv import load_dotenv

# ============================================================================
# CONFIGURATION: Replace with your actual Fingrid Open Data API key
# Get your API key from: https://www.fingrid.fi/en/electricity-market/electricity-market-information/open-data-api/
# ============================================================================
API_KEY = "your_fingrid_api_key_here"  # Optional fallback; prefer environment variable

# Load environment variables from a local .env file if present (no user prompt)
load_dotenv()


def fetch_electricity_data(start_date: str, end_date: str, api_key: str = None):
    """
    Fetches electricity consumption data (MW) from Fingrid Open Data API
    for a given start and end date.
    
    Args:
        start_date (str): Start date in format 'YYYY-MM-DD'
        end_date (str): End date in format 'YYYY-MM-DD'
        api_key (str): Optional API key (uses predefined API_KEY if not provided)
    
    Returns:
        list: JSON data from Fingrid API if successful, else None
    """
    # Prefer the environment variable first (so user can set it in .env)
    key = os.getenv("FINGRID_API_KEY") or api_key or API_KEY

    # Treat common placeholder values as missing
    if not key or str(key).strip() == "" or str(key) in ("your_fingrid_api_key_here", "your_api_key_here"):
        # No API key: switch to demo mode and return synthetic hourly data
        print("No API key found — running in demo mode with synthetic data.")
        return _generate_demo_data(start_date, end_date)


    # Fingrid Open Data API URL for electricity consumption
    # Documentation: https://www.fingrid.fi/en/electricity-market/electricity-market-information/open-data-api/
    url = "https://api.fingrid.fi/v1/variable/hourly"

    # Prepare request parameters
    # Variable ID 124 = Electricity consumption in Finland (MW)
    params = {
        "variable": 124,
        "start_time": f"{start_date}T00:00:00Z",
        "end_time": f"{end_date}T23:59:59Z"
    }

    headers = {
        "x-api-key": key
    }

    try:
        print(f"Fetching electricity consumption data from {start_date} to {end_date}...")
        response = requests.get(url, headers=headers, params=params)
        
        # Handle HTTP errors
        if response.status_code == 401:
            print("Error: Unauthorized - Invalid API key. Please check your API key.")
            return None
        elif response.status_code == 403:
            print("Error: Forbidden - You don't have permission to access this resource.")
            return None
        elif response.status_code == 404:
            print("Error: Not found - The requested endpoint does not exist.")
            return None
        
        response.raise_for_status()  # raises HTTPError for bad responses
        data = response.json()
        
        # Check if data is empty
        if not data:
            print("Warning: No data returned for the specified date range.")
            return []
        
        return data

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        print(f"Status code: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to Fingrid API. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("Error: Request timed out. The server took too long to respond.")
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

    return None


def _generate_demo_data(start_date: str, end_date: str):
    """
    Generate synthetic hourly electricity consumption data between two dates.
    Returns a list of dictionaries with 'start_time' and 'value' keys to mimic Fingrid response.
    """
    from datetime import datetime, timedelta
    import math
    import random

    try:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")
    except Exception:
        return []

    data = []
    # base consumption level (MW)
    base = 6500

    current = start_dt
    while current <= end_dt + timedelta(hours=23):
        # daily pattern: higher during daytime (6-20), lower at night
        hour = current.hour
        day_factor = 1.0
        if 6 <= hour <= 20:
            day_factor = 1.05 + 0.1 * math.sin((hour - 6) / 14.0 * math.pi)
        else:
            day_factor = 0.9 + 0.05 * math.cos(hour / 24.0 * 2 * math.pi)

        # weekly modifier (weekends slightly lower)
        weekday = current.weekday()
        week_factor = 0.95 if weekday >= 5 else 1.0

        # random noise
        noise = random.uniform(-150, 150)

        value = base * day_factor * week_factor + noise

        data.append({
            "start_time": current.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "value": round(value, 2)
        })

        current += timedelta(hours=1)

    return data

# Example of how to use this module
if __name__ == "__main__":
    start = input("Enter start date (YYYY-MM-DD): ")
    end = input("Enter end date (YYYY-MM-DD): ")

    # Validate date format
    try:
        datetime.strptime(start, "%Y-%m-%d")
        datetime.strptime(end, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        exit(1)

    data = fetch_electricity_data(start, end)
    if data:
        print(f"\nRetrieved {len(data)} records from Fingrid API")
        print("First record:", data[0] if isinstance(data, list) else "Data received")
    else:
        print("No data retrieved.")
