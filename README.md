# Fingrid Energy App

A Python application for analyzing electricity consumption data from Finland using the Fingrid Open Data API.

## Overview

This application fetches real-time and historical electricity consumption data (in MW) from Finland's national grid operator, Fingrid. Users can:

- Query electricity consumption data for a specific date range
- View data in a formatted table
- Calculate consumption statistics (average, max, min)
- Visualize consumption trends with charts

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- A Fingrid Open Data API key

## Installation

### 1. Clone or Download the Project

Navigate to your project directory:
```bash
cd fingrid_energy_app
```

### 2. Install Dependencies

Install all required packages using the requirements.txt file:

```bash
pip install -r requirements.txt
```

This will install:
- **requests** – for making HTTP requests to the API
- **pandas** – for data manipulation and analysis
- **matplotlib** – for data visualization
- **python-dotenv** – for managing environment variables

### 3. Set Up Your API Key

#### Option A: Using Environment Variables (Recommended)

1. Create a `.env` file in the project root directory
2. Add your Fingrid API key:
   ```
   FINGRID_API_KEY=your_actual_api_key_here
   ```
3. Save the file

#### Option B: Set System Environment Variable

Alternatively, set `FINGRID_API_KEY` as a system environment variable:

**Windows (PowerShell):**
```powershell
[Environment]::SetEnvironmentVariable("FINGRID_API_KEY", "your_api_key", "User")
```

**Windows (Command Prompt):**
```cmd
setx FINGRID_API_KEY "your_api_key"
```

**macOS/Linux:**
```bash
export FINGRID_API_KEY="your_api_key"
```

### 4. Obtain a Fingrid API Key

1. Visit [Fingrid Open Data API](https://www.fingrid.fi/en/electricity-market/electricity-market-information/open-data-api/)
2. Register for an account
3. Generate an API key from your account dashboard
4. Add the key to your `.env` file or environment variables

## Project Structure

```
fingrid_energy_app/
├── api_client.py      # API client module for Fingrid requests
├── main.py            # Main application logic and user interface
├── requirements.txt   # Python package dependencies
├── .env               # Environment variables (API key)
└── README.md          # This file
```

## File Descriptions

### api_client.py
Handles all communication with the Fingrid Open Data API:
- Reads API key from environment variables
- Accepts start and end dates as parameters
- Fetches electricity consumption data (MW)
- Returns data in JSON format
- Handles HTTP errors with user-friendly messages

### main.py
Provides the user interface and program logic:
- Prompts user for date range (YYYY-MM-DD format)
- Validates date inputs
- Calls the API client to fetch data
- Displays data as a formatted table
- Calculates consumption statistics
- Offers data visualization with matplotlib

### requirements.txt
Lists all Python package dependencies required for the project.

### .env
Stores sensitive information (API keys) locally. **Never commit this file to version control.**

## Usage

Run the program from the command line:

```bash
python main.py
```

### Example Run

```
============================================================
Welcome to Fingrid Energy Data Analyzer
============================================================

Enter start date (YYYY-MM-DD): 2024-01-01
Enter end date (YYYY-MM-DD): 2024-01-31

Fetching data from Fingrid API...

============================================================
Electricity Consumption Data
============================================================
            time  value
0  2024-01-01 00:00:00  6850.50
1  2024-01-01 01:00:00  6725.30
2  2024-01-01 02:00:00  6580.20
... (more records)
============================================================

============================================================
Electricity Consumption Statistics
============================================================
Average Consumption (MW): 6750.25
Maximum Consumption (MW): 7200.50
Minimum Consumption (MW): 6200.30
Total Records: 744
============================================================

Would you like to visualize the data? (yes/no): yes
```

A chart window will open showing electricity consumption over time.

## Expected Output

### Table Output
- Displays all records from the API in a formatted pandas DataFrame table
- Shows timestamp and consumption value (MW) for each record

### Statistics
- **Average Consumption**: Mean electricity consumption in MW
- **Maximum Consumption**: Peak consumption in the date range
- **Minimum Consumption**: Lowest consumption in the date range
- **Total Records**: Number of data points fetched

### Visualization
- Line chart showing consumption trends over the specified period
- X-axis: Date and time
- Y-axis: Electricity consumption in MW
- Grid lines for easier reading

## Error Handling

The application handles various error scenarios gracefully:

- **Invalid date format**: Prompts user to re-enter in correct format
- **End date before start date**: Displays error and exits
- **API key missing**: Shows helpful error message with instructions
- **Network errors**: Handles connection failures and timeouts
- **API errors**: Displays HTTP error codes with descriptions

## Troubleshooting

### `ModuleNotFoundError: No module named 'requests'`
**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

### `Error: API key not found`
**Solution**: Ensure your `.env` file exists and contains:
```
FINGRID_API_KEY=your_actual_api_key
```

### `HTTP error occurred: 401 Unauthorized`
**Solution**: Your API key is invalid or expired. Generate a new one from the Fingrid website.

### No data returned
**Solution**: 
- Check that the date range is valid
- Verify the API endpoint is correct
- Ensure you have an active internet connection

## Security Notes

-  **Never commit the `.env` file to version control** – it contains sensitive API keys
- Add `.env` to your `.gitignore` file:
  ```
  .env
  ```
- Keep your API key confidential

## Future Enhancements

Potential improvements to the application:

- Add data export to CSV/Excel formats
- Support for multiple regions in Finland
- Compare consumption across different time periods
- Real-time data updates
- Database storage for historical analysis
- Web interface using Flask or Django

## Resources

- [Fingrid Open Data API Documentation](https://www.fingrid.fi/en/electricity-market/electricity-market-information/open-data-api/)
- [Requests Library Documentation](https://requests.readthedocs.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html)

## License

This project is provided as-is for educational and research purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review the Fingrid API documentation
3. Verify all dependencies are installed correctly

---

**Happy energy data analyzing!** 
# fingrid_energy_application
