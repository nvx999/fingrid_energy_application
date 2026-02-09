# Quick Setup Guide

## Step 1: Get Your Fingrid API Key

1. Visit: https://www.fingrid.fi/en/electricity-market/electricity-market-information/open-data-api/
2. Register for an account
3. Generate your API key from your account dashboard
4. Copy the API key

## Step 2: Add Your API Key to the Code

Open `api_client.py` and find this line (around line 9):

```python
API_KEY = "your_fingrid_api_key_here"
```

Replace `"your_fingrid_api_key_here"` with your actual API key:

```python
API_KEY = "d1234567890abcdef1234567890abcdef"
```

## Step 3: Run the Program

In PowerShell, run:

```powershell
python main.py
```

Or use the virtual environment directly:

```powershell
.\.venv\Scripts\python.exe main.py
```

## Step 4: Follow the Prompts

- Enter start date: `2026-01-01`
- Enter end date: `2026-01-31`
- View the results table and statistics
- Choose whether to see a visualization

## What the Program Does

✅ **Fetches Data**: Retrieves electricity consumption (MW) from Fingrid API  
✅ **Displays Table**: Shows data in a readable format  
✅ **Statistics**: Calculates total, average, min, max consumption  
✅ **Visualization**: Optional chart showing consumption over time  
✅ **Error Handling**: Gracefully handles network issues and invalid dates  

## Troubleshooting

### "Error: API key not configured"

→ Make sure you added your real API key to line 9 of `api_client.py`

### "Invalid API key" or "Unauthorized"

→ Your API key is wrong or expired. Get a new one from Fingrid website

### "No module named 'pandas'" or similar

→ Run: `pip install -r requirements.txt`

### "Enter start date" prompt but nothing happens

→ The program is waiting for your input. Type a date like `2026-01-01` and press Enter

---

**That's it! Your program is ready to analyze Fingrid electricity consumption data.** 🔌📊
