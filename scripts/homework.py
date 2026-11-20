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


# %%

# OBJECTIVE 2
print("- Technical questions from the Data Team:")

print(
    "Question 1: What is the number of lines and columns in our original datasets and in our final dataset?"
)

print("Answer:")
print("Sales Part 1:", df_sales1.shape)
print("Sales Part 2:", df_sales2.shape)
print("Mapping:", df_mapping.shape)
print("Final dataset:", df_finalsales.shape)

# %%

print("Question 2: What are the column names in the final dataset?")

print("Answer:")
print(df_finalsales.columns)

# %%

print("Question 3: What are the top 5 lines of our dataset ?")

print("Answer:")
print(df_finalsales.head(5))

# %%
print("Question 4: What are the last 5 lines of our dataset?")

print("Answer:")
print(df_finalsales.tail(5))

# %%

print("Question 5: Make a general statistical description of all the dataset.")

print("Answer:")
print(df_finalsales.describe(include="all"))

# %%

print("- Business questions from the operational team:")

print("Question 1: How many orders do we have?")

print("Answer:")
print("There are", df_finalsales["Order ID"].nunique(), "total orders.")

# %%

print("Question 2: What is the total sales amount?")

print("Answer:")
print("The total sales amount is", df_finalsales["total_sales"].sum())

# %%

print(
    "Question 3: Who are the top 3 customers that make the most purchases (order count)?"
)

print("Answer:")
print(
    df_finalsales.groupby("Customer Name")["Order ID"]
    .nunique()
    .sort_values(ascending=False)
    .head(3)
)

# %%

print("Question 4: What is the total Sales for France?")

print("Answer:")
print(df_finalsales[df_finalsales["Country"] == "France"]["total_sales"].sum())

# %%

print(
    "Question 5: How much does the total Sales for France represent compared to the total global Sales?"
)

print("Answer:")
print(
    round(
        df_finalsales[df_finalsales["Country"] == "France"]["total_sales"].sum()
        / df_finalsales["total_sales"].sum()
        * 100,
        2,
    ),
    "%",
)

# %%

# OBJECTIVE 3 (Optional): Graph Analysis

# Note: The dataset doesn't have a Gender or Department column, so the graphs cannot be created using the available data.

# %%
