
import pandas as pd
import os

# EXERCISE 1: 

df = pd.read_csv("data/messy_sales.csv")

print("INITIAL DATA:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())

# Data quality issues:
# 1. Some columns have soke missing values
# 2. order_date has inconsistent date formats and some wrong entries
# 3. unit_price contains dollar signs and commas instead of numbers


# EXERCISE 2: 

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("\nUPDATED COLUMN NAMES:")
print(df.columns.tolist())


# EXERCISE 3: 

print("\nSHAPE BEFORE CLEANING:")
print(df.shape)

# Convert dates 
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce", format="mixed"
)

df = df.dropna(subset=["order_id", "order_date"])

# Clean unit_price and convert it to a number.
df["unit_price"] = pd.to_numeric(
    df["unit_price"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# Convert quantity_sold to a number.
df["quantity_sold"] = pd.to_numeric(
    df["quantity_sold"], errors="coerce"
)

# Fill missing numeric values with their column means.
df["unit_price"] = df["unit_price"].fillna(
    df["unit_price"].mean()
)

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

df["quantity_sold"] = df["quantity_sold"].round().astype(int)

print("\nSHAPE AFTER CLEANING:")
print(df.shape)

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())


# EXERCISE 4: 

print("\nINVALID DATES:")
print(df["order_date"].isna().sum())

df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUPDATED DATA TYPES:")
print(df.dtypes)


# EXERCISE 5: 

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nSHAPE AFTER REMOVING DUPLICATES:")
print(df.shape)


# EXERCISE 6: 

print("\nDESCRIPTIVE STATISTICS:")
print(df.describe())

# Remove placeholder quanitites 

df = df[df["quantity_sold"] != 9999]

print("\nFINAL SHAPE:")
print(df.shape)


# EXERCISE 7: 

os.makedirs("data", exist_ok=True)

df.to_csv("data/clean_sales.csv", index=False)

# 
cleaned_df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nFINAL FILE INFORMATION:")
cleaned_df.info()

print("\nCLEANING COMPLETE!")


# REFLECTION 


# 1. Filling missing values feels the most ambiguous because
# the average might not always show the actual missing
# value. 

# 2. I didn't really make comments, so they would just see notes I made to myself.

# 3. The biggest thing I noticed was how messy the original
# data was. Dates had different formats, prices had currency
# symbols, and some orders had an unrealistic quantity.


#AI STATEMENT: Doing this out of class was not optimal so a lot of this I learned from AI
#So sorry if I did some stuff wrong.
