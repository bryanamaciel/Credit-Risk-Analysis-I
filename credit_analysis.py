# ==============================================
# CREDIT RISK DATA ANALYSIS
# ==============================================

# -------- STEP 1: IMPORT LIBRARIES --------
import pandas as pd
import matplotlib.pyplot as plt


# -------- STEP 2: LOAD DATASET --------
# Make sure the CSV file is in the SAME folder as this script
df = pd.read_csv("credit_risk_dataset.csv")

print("\nDataset loaded successfully!\n")


# -------- STEP 3: BASIC DATA OVERVIEW --------
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
df.info()

print("\nDescriptive Statistics:")
print(df.describe())


# -------- STEP 4: CHECK FOR DUPLICATES --------
print("\nTotal Rows:", df.shape[0])
print("Duplicate Rows:", df.duplicated().sum())


# -------- STEP 5: CHECK FOR MISSING VALUES --------
print("\nMissing Values Per Column:")
print(df.isnull().sum())


# -------- STEP 6: VISUAL 1 - Loan Amount Distribution --------
plt.figure()
plt.hist(df["loan_amnt"].dropna())
plt.title("Distribution of Loan Amount")
plt.xlabel("Loan Amount")
plt.ylabel("Frequency")
plt.show()


# -------- STEP 7: VISUAL 2 - Loan Status Distribution --------
print("\nLoan Status Counts:")
print(df["loan_status"].value_counts())

plt.figure()
df["loan_status"].value_counts().plot(kind="bar")
plt.title("Loan Status Distribution")
plt.xlabel("Loan Status")
plt.ylabel("Count")
plt.show()


# -------- STEP 8: VISUAL 3 - Avg Loan Amount by Loan Status --------
plt.figure()
df.groupby("loan_status")["loan_amnt"].mean().plot(kind="bar")
plt.title("Average Loan Amount by Loan Status")
plt.ylabel("Average Loan Amount")
plt.show()
