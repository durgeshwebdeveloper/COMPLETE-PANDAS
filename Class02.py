# Working with Pandas Contd. 
# DataFrames, Viewing , Selecting and Indexing Data, Data Slicing.

# 1. Creating a DataFrame: Create a DataFrame from a dictionary.
# Create a Pandas DataFrame from the following dictionary where keys represent column names and views represent the data.
# data = {
#     'Name': ["Alice", "Bob","charlie"],
#     "Age": [25,30,35],
#     "City": [ 'New York', 'Los Angeles', "Chicago"]
# }
import pandas as pd 
# Creating a DataFrame from a dictionary 
data = {
    'Name': ["Durgesh", "Shivya","Shilpa"],
    "Age": [25,30,35],
    "City": [ 'New York', 'Los Angeles', "Chicago"]
}
df = pd.DataFrame(data)
print(df)
# Output: 
#       Name  Age         City
# 0    Alice   25     New York
# 1      Bob   30  Los Angeles
# 2  charlie   35      Chicago

# 2. Viewing Data: Display the first few rows of a DataFrame
# Given the following DataFrame, show the first 2 rows. 
import pandas as pd 
data = {
    'Name': ['Durgesh','Shivya', 'Shilpa', 'Anoop'],
    'Age': [ 25,30,35,40],
    'City': ['New York', 'Los Angles','Chicago', 'Houston' ]
}
df = pd.DataFrame(data)
# Viewing the first two row 
print((df.head(2)))
# Output: The 'head()' function is used to display the first few rows of the DataFrame.
# 0  Durgesh   25    New York
# 1   Shivya   30  Los Angles

# 3. Selecting Columns: Selecting Specific columns from a DataFrame.
# Select the 'Name' and 'City' columns from the following DataFrame.
import pandas as pd 
data = {
    'Name': ['Durgesh','Shivya', 'Shilpa', 'Anoop'],
    'Age': [ 25,30,35,40],
    'City': ['New York', 'Los Angles','Chicago', 'Houston' ]
}
df = pd.DataFrame(data)
# Selecting 'Name' and 'City' columns 
selected_columns = df[['Name', 'City']]
print(selected_columns)
# Output: You can select multiples columns by passing a list of column names to the DataFrame.
#       Name        City
# 0  Durgesh    New York
# 1   Shivya  Los Angles
# 2   Shilpa     Chicago
# 3    Anoop     Houston

# 4.Selecting Rows by Index: Selecting a row by its index using 'iloc'. 
# From the following DataFrame, select second row using its index (Integer Position). 
import pandas as pd
data = {
    'Name': ['Durgesh','Shivya', 'Shilpa', 'Anoop'],
    'Age': [ 25,30,35,40],
    'City': ['New York', 'Los Angles','Chicago', 'Houston' ]
}
df = pd.DataFrame(data)
# Selecting the second row using iloc.
second_row = df.iloc[1]
print(second_row)
# Output: The 'iloc[]' function is used to select rows by their integer index position.
# Name        Shivya
# Age             30
# City    Los Angles
# Name: 1, dtype: object

# 5. Data Slicing: Slice a DataFrame to get specific rows and columns 
# From the following DataFrame, select the first rows and only  the 'Name' and 'Age' Columns.
import pandas as pd
data = {
    'Name': ['Durgesh','Shivya', 'Shilpa', 'Anoop'],
    'Age': [ 25,30,35,40],
    'City': ['New York', 'Los Angles','Chicago', 'Houston' ]
}
df = pd.DataFrame(data)
# Slicing the DataFrame : first two rows and "Name" and "Age" columns
sliced_df = df.loc[:1, ['Name', 'Age']]
print(sliced_df)
# Output: The 'loc[]' function is used to slice a DataFrame based on row indices and columns names.
#       Name  Age
# 0  Durgesh   25
# 1   Shivya   30

# These examples demonstrate how to create and work with DataFrames, select rows and columns, and perform slicing in Pandas. .
