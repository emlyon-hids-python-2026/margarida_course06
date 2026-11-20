# OBJECTIVE 1

# %%

# Importing pandas
import pandas as pd

# %%

# Load data
df_sales1 = pd.read_csv("../data/Sales_MedicStore_part1.csv", sep=";")
df_sales2 = pd.read_csv("../data/Sales_MedicStore_part2.csv", sep=";")
df_mapping = pd.read_excel("../data/Mapping.xlsx")

# %%

print(df_sales1)
print(df_sales2)
print(df_mapping)

# %%

lst_sales = [df_sales1, df_sales2]

df_sumsales = pd.concat(lst_sales, ignore_index=True)

# Check if rows check out
print(df_sales1.shape)
print(df_sales2.shape)
print(df_sumsales.shape)

# %%

# merge tables into total_sales
df_finalsales = pd.merge(df_sumsales, df_mapping, on="Sub-Category", how="left")


print(df_finalsales.shape)

# %%

# Check columns before
print(df_finalsales.columns)

df_finalsales["total_sales"] = df_finalsales["Quantity"] * df_finalsales["Unit Price"]

# Check columns after
print(df_finalsales.columns)

# %%

# Export as excel file
df_finalsales.to_excel("../data/df_finalsales.xlsx", index=False)


# OBJECTIVE 2

# %%
