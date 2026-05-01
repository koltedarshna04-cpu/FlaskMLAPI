import pandas as pd
import os

# ---------------------------
# 1. Extract (read raw CSV from Downloads)
# ---------------------------
raw_file = "C:/Users/lenovo/Downloads/Amazon Sale Report.csv"
if not os.path.exists(raw_file):
    raise FileNotFoundError(f"{raw_file} not found in Downloads folder")

df = pd.read_csv(raw_file)

# ---------------------------
# 2. Transform (clean data)
# ---------------------------
# Convert Date column safely
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Create monthly column
df['OrderMonth'] = df['Date'].dt.to_period('M').dt.to_timestamp()

# Remove cancelled orders if Status column exists
if 'Status' in df.columns:
    df_clean = df[df['Status'] != 'Cancelled']
else:
    df_clean = df.copy()

# ---------------------------
# 3. Load (save cleaned CSV into project folder)
# ---------------------------
output_dir = "data"
os.makedirs(output_dir, exist_ok=True)

output_file = os.path.join(output_dir, "clean_amazon_orders.csv")
df_clean.to_csv(output_file, index=False)

print(f"ETL pipeline executed successfully. Clean dataset saved at {output_file}")
