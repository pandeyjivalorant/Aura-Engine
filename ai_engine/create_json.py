import pandas as pd
import os

# Sahi fixed path jo aapke File Manager ke hisaab se hai
csv_path = os.path.expanduser('~/Downloads/archive (1)/dataset/train.csv')
output_path = 'data/products.json'

# Folder check karein
os.makedirs('data', exist_ok=True)

print(f"Checking file at: {csv_path}")

if not os.path.exists(csv_path):
    print("ERROR: CSV abhi bhi nahi mili! Ek baar check karein ki file ka naam 'train.csv' hi hai na?")
else:
    print("Step 1: Reading CSV... (Isme thoda time lag sakta hai kyunki file 1.7GB hai)")
    try:
        # 1000 rows limit for speed
        df = pd.read_csv(csv_path, usecols=['PRODUCT_ID', 'TITLE']).head(1000)
        
        print("Step 2: Converting to JSON...")
        df.to_json(output_path, orient='records', indent=4)
        
        print(f"DONE! File ban gayi: {os.path.abspath(output_path)}")
    except Exception as e:
        print(f"Error: {e}")