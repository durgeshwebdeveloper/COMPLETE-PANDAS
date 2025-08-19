     #  Working with Pandas contd.
# Merge data : concat, join & append, Grouping & aggregation 

# 1. Merging DAta using 'concat': Concatenate two  DataFrames vertically
# You have the foolowing two DataFrames.
import pandas as pd
df1  = pd.DataFrame({
    'Name':['Durgesh', 'Shivya'],
    'Age': [25, 30]
})
df2 = pd.DataFrame({
    'Name': ['Anoop', 'Shilpa'],
    'Age': [28, 30]
})
# Concatenate these DataFrames vertically.
df_concat = pd.concat([df1, df2])
print(df_concat)
# Output: The 'concat() function is used to concatenate DataFrames along a particular axis (in this case, rows)'
#       Name  Age
# 0  Durgesh   25
# 1   Shivya   30
# 0    Anoop   28
# 1   Shilpa   30

# Appending Data : Append a row to a DataFrame 
# Append a new row with 'Name = Durgesh' and 'Age = 23' to the following DataFrame. 
import pandas as pd 
df = pd.DataFrame({
    'Name':['Durgesh', 'Shivya', 'Anoop', 'Shilpa'],
    'Age': [25, 30, 35,67] 
})
# Appending a new row to the DataFrame 
new_row = pd.DataFrame({'Name':['Sanju'], 'Age':[45]})
df_appended = pd.concat([df,new_row] , ignore_index = True)
print(df_appended)
# Output: The 'append() function is used to add new rows to a DataFrame.  { latest Pandas uses concat() instead of using append()}
#       Name  Age
# 0  Durgesh   25
# 1   Shivya   30
# 2    Anoop   35
# 3   Shilpa   67
# 4    Sanju   45

# 4. Joining Data: Perform   a  left join between two DataFrames.
# You have the following two DataFrames.
import pandas as pd 
df1  = pd.DataFrame({
    'Name': ['Durgesh', 'Shivya', 'Shilpa'],
    "Age": [25,56,34]
})
df2 = pd.DataFrame({
    'Name': ['Durgesh', 'Shilpa','Anoop'],
    'City': ['New York', 'Chicago', 'Delhi']   
})

# Perform a left join on 'Name' column  to merge 'df2' into 'df1'
df_joined = df1.merge(df2, on='Name', how='left')
print(df_joined)
# Output: The 'merge()' function is used to perform SQL -style joins. Here, a left join keeps all rows from 'df1'
# matcing rows from 'df2' , and fills unmatched rows with 'NaN'.
#       Name  Age      City
# 0  Durgesh   25  New York
# 1   Shivya   56       NaN
# 2   Shilpa   34   Chicago

# 4. Grouping Data : Grouping by a column and calculating the sum
# Grouping the following DataFrame by the 'Department' column and calculate the total salary for each department. 
import pandas as pd 
df = pd.DataFrame({
    'Emplyee': ['Durgesh', 'Shivya', 'Shilpa', 'Saroj'],    
    'Department': ['HR','IT','HR', 'IT'],
    'Salary': [ 50000, 60000, 55000, 62000]
})
# Grouping by 'Department' and Calculating the sum of 'Salary'
salary_sum  = df.groupby('Department')['Salary'].sum()
print(salary_sum)
# Output: The 'groupby()' function is used to group data by one or more columns, and aggregation functions (like'sum()') are applied to compute the result. 
# Department
# HR    105000
# IT    122000
# Name: Salary, dtype: int64

# 5. Aggregation : Grouping by multiple columns and calculating the mean 
# Group the following DataFrame by 'Department' and 'City', then calculate the average salary for each combination. 
import pandas as pd 
df = pd.DataFrame({
    'Emplyee': ['Durgesh', 'Shivya', 'Shilpa', 'Saroj'],    
    'Department': ['HR','IT','HR', 'IT'],
    'City': ['New York', 'Chicago', 'New York', ''] ,
    'Salary': [ 50000, 60000, 55000, 62000]
})
# Grouping by 'Department' and 'City' and calculating the mean salary
salary_mean = df.groupby(['Department', 'City'])['Salary'].mean()
print(salary_mean)
# Output: In this example, the data is grouped by both 'Department' and 'City', and the 'mean()' function calculates the average salary for each group. 
# Department  City    
# HR          New York    52500.0
# IT                      62000.0
#             Chicago     60000.0
# Name: Salary, dtype: float64

# These examples demonstrate how to merge data using 'concat', 'join', and 'append', as well as how to perform grouping and aggregatoin operations in Pandas.
