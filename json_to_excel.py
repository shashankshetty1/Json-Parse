import json
import pandas as pd

# Load JSON
with open("PowerBIPerformanceDataa.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Power BI logs usually store rows inside "events"
if isinstance(data, dict) and "events" in data:
    df = pd.json_normalize(data["events"])
elif isinstance(data, list):
    df = pd.json_normalize(data)
else:
    df = pd.json_normalize(data)

# Convert start and end to datetime
df["start_dt"] = pd.to_datetime(df["start"], errors="coerce")
df["end_dt"]   = pd.to_datetime(df["end"], errors="coerce")

# Create duration column in milliseconds
df["duration_ms"] = ((df["end_dt"] - df["start_dt"])
                     .dt.total_seconds() * 1000).round(0)

# Optional: drop helper datetime columns
df = df.drop(columns=["start_dt", "end_dt"])

# Save to Excel
df.to_excel("Performance_Reporta.xlsx", index=False)

print("Excel file created successfully with duration column")
