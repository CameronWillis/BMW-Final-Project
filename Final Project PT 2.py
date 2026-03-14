
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("bmw.csv")
print(df.head())
print(df.info())
print("\nMissing Values:")
print(df.isna().sum())
print("\nSummary Statistics:")
print(df.describe())
#some basic info

#cleaned case sensitvity and _ with " " to help keep the variables clean and consistent
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")
    
#most common bmw model
if "model" in df.columns:
    print("\nMost Common Models:")
    print(df["model"].value_counts().head())
else:
    print("N/A")
    #average bmw price
if "price" in df.columns:
    print("\nAverage Price:", df["price"].mean())
else:
    print("N/A")
    #Fuel Types
if "fueltype" in df.columns:
    print("\nFuel Type Distribution:")
    print(df["fueltype"].value_counts())
else:
    print("N/A")
    #price by year average
if "year" in df.columns and "price" in df.columns:
    print("\nAverage Price by Year:")
    print(df.groupby("year")["price"].mean())
else:
    print('N/A')
    
if "enginesize" in df.columns and "price" in df.columns:
    print("\nCorrelation Matrix for Price and Engine Size:")
    print(df.corr(numeric_only=True))
else:
    print('N/A')
    #Cleaned dataset
df.to_csv("bmw_cleaned.csv", index=False)
print("\nCleaned dataset saved as bmw_cleaned.csv")

price_by_year = df.groupby("year")["price"].mean()

plt.figure()
price_by_year.plot(kind="line", marker="o")

plt.title("Average BMW Price by Year")
plt.xlabel("Year")
plt.ylabel("Average Price")
plt.tight_layout()
#save plot as png
plt.savefig("price_by_year.png")
plt.close()

#fuel type bar chart

fuel_counts = df["fuelType"].value_counts()

plt.figure()
fuel_counts.plot(kind="bar")

plt.title("Distribution of BMW Fuel Types")
plt.xlabel("Fuel Type")
plt.ylabel("Number of Cars")
plt.tight_layout()
#save plot as png
plt.savefig("fuel_type_distribution.png")
plt.close()

#mileage vs price chart

plt.figure()
plt.scatter(df["mileage"], df["price"])

plt.title("Mileage vs Price of BMW Cars")
plt.xlabel("Mileage")
plt.ylabel("Price")
plt.tight_layout()
#save plot as png
plt.savefig("mileage_vs_price.png")
plt.close()

print("Charts saved successfully.")

