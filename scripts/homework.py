# %% OBJECTIVE 1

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


# %% OBJECTIVE 2

# Technical questions from the Data Team:

print("- Technical questions from the Data Team:")

# Question 1: What is the number of lines and columns in our original datasets and in our final dataset?

print(
    "Question 1: What is the number of lines and columns in our original datasets and in our final dataset?"
)
print("Answer:")

nb_lines_sales_part1 = df_sales1.shape
print("Sales Part 1:", nb_lines_sales_part1)

nb_lines_sales_part2 = df_sales2.shape
print("Sales Part 2:", nb_lines_sales_part2)

nb_lines_mapping = df_mapping.shape
print("Mapping:", nb_lines_mapping)

nb_lines_final = df_finalsales.shape
print("Final dataset:", nb_lines_final)


# Question 2: What are the column names in the final dataset?

print("Question 2: What are the column names in the final dataset?")
print("Answer:")

nb_columns = df_finalsales.columns
print(nb_columns)


# Question 3: What are the top 5 lines of our dataset?

print("Question 3: What are the top 5 lines of our dataset?")
print("Answer:")

top_5_lines = df_finalsales.head(5)
print(top_5_lines)


# Question 4: What are the last 5 lines of our dataset?

print("Question 4: What are the last 5 lines of our dataset?")
print("Answer:")

last_5_lines = df_finalsales.tail(5)
print(last_5_lines)


# Question 5: Make a general statistical description of all the dataset.

print("Question 5: Make a general statistical description of all the dataset.")
print("Answer:")

statistical_description = df_finalsales.describe(include="all")
print(statistical_description)


# %%

# Business questions from the operational team:

print("- Business questions from the operational team:")

# Question 1: How many orders do we have?

print("Question 1: How many orders do we have?")
print("Answer:")

total_orders = df_finalsales["Order ID"].nunique()
print("There are", total_orders, "total orders.")


# Question 2: What is the total sales amount?

print("Question 2: What is the total sales amount?")
print("Answer:")

total_sales_amount = df_finalsales["total_sales"].sum()
print("The total sales amount is", total_sales_amount)


# Question 3: Who are the top 3 customers that make the most purchases (order count)?

print(
    "Question 3: Who are the top 3 customers that make the most purchases (order count)?"
)
print("Answer:")

top_3_customers = (
    df_finalsales.groupby("Customer Name")["Order ID"]
    .nunique()
    .sort_values(ascending=False)
    .head(3)
)

print(top_3_customers)


# Question 4: What is the total Sales for France?

print("Question 4: What is the total Sales for France?")
print("Answer:")

total_sales_france = df_finalsales[df_finalsales["Country"] == "France"][
    "total_sales"
].sum()

print(total_sales_france)


# Question 5: How much does the total Sales for France represent compared to the total global Sales?

print(
    "Question 5: How much does the total Sales for France represent compared to the total global Sales?"
)
print("Answer:")

ratio_sales_france = (total_sales_france / total_sales_amount) * 100

print(round(ratio_sales_france, 2), "%")


# %% OBJECTIVE 3 (Optional): Graph Analysis

# Note: The dataset doesn't have a Gender or Department column, so the graphs cannot be created using the available data.


# %% OBJECTIVE 4

# Create a dictionary for Technical Team analysis results

dict_technical_analysis = {
    "What is the number of lines and columns in our original datasets and in our final dataset?": {
        "Sales Part 1": {
            "Rows": nb_lines_sales_part1[0],
            "Columns": nb_lines_sales_part1[1],
        },
        "Sales Part 2": {
            "Rows": nb_lines_sales_part2[0],
            "Columns": nb_lines_sales_part2[1],
        },
        "Mapping": {"Rows": nb_lines_mapping[0], "Columns": nb_lines_mapping[1]},
        "Final dataset": {"Rows": nb_lines_final[0], "Columns": nb_lines_final[1]},
    },
    "Make a general statistical description of all the dataset.": statistical_description,
}


# Export Technical Question 1
df_technical_q1 = pd.DataFrame(
    [nb_lines_sales_part1, nb_lines_sales_part2, nb_lines_mapping, nb_lines_final],
    index=["Sales Part 1", "Sales Part 2", "Mapping", "Final Dataset"],
    columns=["Rows", "Columns"],
)

df_technical_q1.to_excel("../data/technical_question1.xlsx")

# Export Technical Question 5
statistical_description.to_excel("../data/technical_question5.xlsx")


# Create a dictionary for Business Team analysis results

dict_business_analysis = {
    "How many orders do we have?": total_orders,
    "What is the total sales amount?": total_sales_amount,
    "Who are the top 3 customers that make the most purchases (order count)?": top_3_customers.to_dict(),
    "What is the total Sales for France?": total_sales_france,
    "How much does the total Sales for France represent compared to the total global Sales?": str(
        round(ratio_sales_france, 2)
    )
    + "%",
}


# Convert the Business dictionary into a DataFrame

df_business_analysis = pd.DataFrame(
    list(dict_business_analysis.items()), columns=["Question", "Answer"]
)


# Export Business Team questions and answers into one Excel file

df_business_analysis.to_excel("../data/business_analysis.xlsx", index=False)
