
import pandas as pd

# Step 1: Load the dataset
df = pd.read_csv("data/support_messages_200.csv")

# Step 2: Display dataset size
print("Total messages:", len(df))

# Step 3: Display column names
print("\nDataset columns:")
print(df.columns.tolist())

# Step 4: Display first 10 messages
print("\nFirst 10 messages:")
print(df.head(10).to_string(index=False))

# Step 5: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 6: Check duplicate message IDs
print("\nDuplicate IDs:", df["message_id"].duplicated().sum())

# Step 7: Check language and message length basics
print("\nMessage length statistics:")
print(df["message"].astype(str).str.len().describe())
