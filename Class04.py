#    Working with Pandas contd. 
# Reshaping, analyzing data for missing values. 
# Filling Missing Values: fill with constant, forward filling, mean. 
# Removing duplicates, Transforming data 

# Reshaping with 'pivot' : Create a pivot table
# You have the following DataFrame of sales data : 
import pandas as pd 
data = {
    'Employee': ['Anoop', 'Sanju', 'Saroj', 'Durgesh'],
    'Month': ['January', 'January', 'February', 'February'],
    'Sales': [200, 150, 300, 250]
}
df = pd.DataFrame(data)

# Create a pivot table where the rows represent employees, columns represent months , and the values  are the sales. 
# Creating a pivot table 
pivot_table = df.pivot(index='Employee',columns = 'Month',values = 'Sales')
print(pivot_table)
# Output: The 'pivot()' function reshapes the DataFrame into a new table where rows are 
# indexed by 'Emplyee', columns by 'Month', and values are filled with 'Sales'
# Month     February  January
# Employee
# Anoop          NaN    200.0
# Durgesh      250.0      NaN
# Sanju          NaN    150.0
# Saroj        300.0      NaN

# 2. Reshaping with 'melt': Unipivot a DataFrame 
# Given the following DataFrame, unipivot it {convert it to long format} so that all months are in a single column.
import pandas as pd 
data = {
    'Employee': ['Durgesh', 'Shilpa'],
    'January': [200,150],
    'Febraury': [300,250],
}
df = pd.DataFrame(data)

# # Using melt to unipivot to the DataFrame 
df_melted = pd.melt(df, id_vars = 'Employee', var_name = 'Month', value_name = 'Sales')
print(df_melted)
# Output: The 'melt() function unpivots the DataFrame transforming the columns 'January' and 'February' into rows and under the 'Month' column.
#   Employee     Month  Sales
# 0  Durgesh   January    200
# 1   Shilpa   January    150
# 2  Durgesh  Febraury     300
# 3   Shilpa  Febraury    250

# 3. Analyzing missing values: Direct missing values in a DataFrames
# You have the following DataFrame with missing values. 
import pandas as pd 
data = {
    'Name': [ 'Durgesh', 'Anoop', 'Saroj', 'Akhil'],
    'Age': [25, None, 35, 40],
    'City': ['New York', 'Ramnagar', None, 'Delhi']
}
df = pd.DataFrame(data)

# Check which cells contain missing values.
# Detecting missing values.
missing_values = df.isnull()
print(missing_values)
# Output: The 'isnull()' function returns a DataFrame of the same shape with 'True' indicating where the missing values are, and 'False' where they are not. 
#     Name    Age   City
# 0  False  False  False
# 1  False   True  False
# 2  False  False  True
# 3  False  False  False

# 4. Handling missing values: Fill missing values with a default value 
# Given the same DataFrame with missing values, fill the missing values in the 'Age' column with the mean age and in the 'City' column with 'Unknown'
import pandas as pd 
data = {
    'Name': [ 'Durgesh', 'Anoop', 'Saroj', 'Akhil'],
    'Age': [25, None, 35, 40],
    'City': ['New York', 'Ramnagar', None, 'Delhi']
}
df  = pd.DataFrame(data)

# Filling missing Values
df['Age'].fillna(df['Age'].mean(), inplace = True)
df['City'].fillna('Unknown', inplace=True)
print(df)
df['City'].fillna('Unknown', inplace=True)
# Output: The 'fillna()' function is used to replace missing values in the 'Age' 
# column with the mean of the non-missing values, and in the 'City' column with 'Unknown'. 
#       Name        Age      City
# 0  Durgesh  25.000000  New York
# 1    Anoop  33.333333  Ramnagar
# 2    Saroj  35.000000   Unknown
# 3    Akhil  40.000000     Delhi

# 5. Dropping missing values: Remove rows with missing data 
# Given the same DataFrame with missing values, drop all rows that contain any missing data. 
import pandas as pd 
data = {
    'Name': [ 'Durgesh', 'Anoop', 'Saroj', 'Akhil'],
    'Age': [25, None, 35, 40],
    'City': ['New York', 'Ramnagar', None, 'Delhi']
}
df  = pd.DataFrame(data)

# Dropping rows with missing values 
df_dropped = df.dropna()
print(df_dropped)
# Output: The 'dropna()' function removes any rows that contain missing data. 
#       Name   Age      City
# 0  Durgesh  25.0  New York
# 3    Akhil  40.0     Delhi

# These examples cover reshaping data using 'pivot' and 'melt', as well as analyzing and handling missing values in a DataFrame with 'isnull()', 'fillna()', and 'dropna()'.