# Here are five example questions on "Removing Duplicates and Transforming Data in Pandas" with thier solutions. 

# 1. Removing Duplicates : Remove duplicate rows from a DataFrame 
# You have the following DataFrame with duplicate rows. 
import pandas as pd 
data = {
    'Name': [ 'Durgesh', 'Sanju', 'Durgesh', 'Saroj' ,'Sanju'],
    'Age': [25,30,25,40, 30 ]
}
df = pd.DataFrame(data)

# Remove the duplicate rows from the DataFrame. 
# Removing duplicate rows
df_unique = df.drop_duplicates()
print(df_unique)
# Output: The 'drop_duplicates()' function removes duplicate rows from the DataFrame , keeping the first occurence by default.
#       Name  Age
# 0  Durgesh   25
# 1    Sanju   30
# 3    Saroj   40

# 2. Remove Duplicates : Keep the last occurence of Duplicate rows 
# In the same DataFrame, instead of keeping the first occurence of duplicate rows, remove duplicates and keep the last occurence.
import pandas as pd 
data = {
    'Name': [ 'Durgesh', 'Sanju', 'Durgesh', 'Saroj' ,'Sanju'],
    'Age': [25,30,25,40, 30 ]
}
df = pd.DataFrame(data)

# Removing the duplicate rows and keeping the last occurence. 
df_last_unique = df.drop_duplicates(keep = 'last')
print(df_last_unique)
# Output: By setting 'keep = last', the 'drop_duplicates()' function retains the last occurence of each duplicate.
#       Name  Age
# 2  Durgesh   25
# 3    Saroj   40
# 4    Sanju   30

# 3. Transforming Data : Apply a function to DataFrame column 
# You have the following DataFrame of a 'employees' ages: 
import pandas as pd 
data = {
    'Name': ['Sanju', 'Anoop', 'Saroj', 'Akhil'],
    'Age': [25,34,67,89]
}
df = pd.DataFrame(data)

# Create a new column called 'Age_in_10_years' by applying a function that adds 10 to the 'Age' column.
# Adding a new column by applying a function
df['Age_in_10_years'] = df['Age'].apply(lambda x: x+ 10)
print(df)
# Output:The 'apply()' function is used to apply a lambda function that adds 10 to the values in the 'Age' column.
#     Name  Age  Age_in_10_years
# 0  Sanju   25               35
# 1  Anoop   34               44
# 2  Saroj   67               77
# 3  Akhil   89               99

# 4. Transforming Data : Apply a custom transformation to multiple columns
# Given the following DataFrame, create a new column 'Discounted_Price' by reducing the 'Price' column by 20%.
import pandas as pd 
data = {
    'Item': ['Laptop', "Phone", 'Tablet'],
    'Price': [ 1000, 800,500]
}
df = pd.DataFrame(data)

# Applying  a custom transformation to the 'Price' column 
df['Disounted_Price'] = df['Price'].apply(lambda x : x * 0.8)
print(df)
# Output: The 'apply()' function is used to reduce the 'Price' column by 20% and create a new column 'Discounted_price'.
#      Item  Price  Disounted_Price
# 0  Laptop   1000            800.0
# 1   Phone    800            640.0
# 2  Tablet    500            400.0

# 5. Removing Duplicates: Remove duplicates based on a specific column 
import pandas as pd 
data = {
    'Name':['Durgesh', 'Sanju', 'Durgesh', 'Akhil', 'Saroj'],
    'Age': [23,34,50,59,56],
    'City':['Ramnagar','Kishunpur', 'Thuthibari', 'Bharwaliya', 'Dharmauli']
}
df = pd.DataFrame(data)

# Remove the duplicates in the 'Name' column, keeping the first occurence .
# Removing duplicates basedon the 'Name' column
df_unique_name = df.drop_duplicates(subset= 'Name')
print(df_unique_name)
# Output: The 'drop_duplicates(subset = 'Name')' function removes rows with duplicate 'Name' values whilekeeping the first occurence of each. 
#       Name  Age        City
# 0  Durgesh   23    Ramnagar
# 1    Sanju   34   Kishunpur
# 3    Akhil   59  Bharwaliya
# 4    Saroj   56   Dharmauli