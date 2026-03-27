
import pandas as pd
import re

# Load raw data
df = pd.read_csv('tableConvert.com_e52dsg.csv')

def clean_price(price_str):
    if not isinstance(price_str, str): return None
    numbers = [float(x) for x in re.findall(r"[-+]?\d*\.\d+|\d+", price_str.replace(',', ''))]
    if not numbers: return None
    avg_price = sum(numbers) / len(numbers)
    return avg_price / 100.0 if 'quintal' in price_str.lower() else avg_price

df['Price_Per_KG_INR'] = df['Price_INR'].apply(clean_price)
df.to_csv('cleaned_tomato_prices_2025.csv', index=False)
print("Data Cleaned Successfully!")
