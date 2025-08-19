# Here are five examples questions on "Filling Missing Values: Fill with constant, Forward Filling, and Mean in Panda" with solutions.

# 1. Fill Missing Values with a Constant 
# You have the following DataFrame with missing Values. 
import pandas as pd 
data = { 
    'Name':['Durgeh', 'Anoop', 'Saroj', 'Akhil'],
    'Age':[25, None, 35, 40],
    'City': ['New York', None,  'Ramnagar', 'Delhi']
}
df = pd.DataFrame(data)

# Filling the missing values in both coluns with the constant value 'Unknown'.
# Filling missing values with a constant 
df_filled = df.fillna('Unknown')
print(df_filled)
# Output: The 'fillna()' is used to replace all missing values with a constant value like "Unknown". 

# 2. Fill Missing Values with the Mean of the Column 
# Given the following DataFrame with missing ages:
import pandas as pd 
data = {
    'Name': ['Durgesh', 'Anoop','Saroj', 'Akhil'],
    'Age': [ 25, None, 35, 34]
}
df  = pd.DataFrame(data)

# Filling the missing values in the 'Age' column with the mean of the non-missing ages.
# Filling missing values with the mean 
df['Age'].fillna(df['Age'].mean(), inplace= True)
print(df)
# Output: The 'fillna()' function is used to replace missing values in the 'Age' column with mean of the non-missing values. 
#       Name        Age
# 0  Durgesh  25.000000
# 1    Anoop  31.333333
# 2    Saroj  35.000000
# 3    Akhil  34.000000

# 3. Forward Fill Missing Values 
# Given the following DataFrame with missing values:
import pandas as pd 
data = {
    'Name': ['Sanju', 'Anoop', 'Durgesh', 'Saroj'],
    'Age':[25,None, 35, None]
}
df = pd.DataFrame(data)

# Fill the missing values in the 'Age' column using the forward fill method.
# Forward filling missing values 
df_filled_ffil = df.fillna(method = 'ffill')
print(df_filled_ffil)
# # Outut:The 'fillna(method = 'ffil')' function fills missing values using the value from the previous row. 
#       Name   Age
# 0    Sanju  25.0
# 1    Anoop  25.0
# 2  Durgesh  35.0
# 3    Saroj  35.0

# 4. Backward Fill Missing Values 
# You have the following DataFrame with missing values. /
import pandas as pd 
data = {
    'Name': ['Sanju', 'Anoop', 'Durgesh', 'Saroj'],
    'Age':[25,None, 35, None]
}
df = pd.DataFrame(data)

# Fill the missing valuess in the 'Age' columns using the backward fill method.
# Backward filling mising values 
df_filled_bfill = df.fillna(method = 'bfill')
print(df_filled_bfill) 
# Output: The 'fillna(method = 'bfill')' function values using the  value from the next row .
#       Name   Age
# 0    Sanju  25.0
# 1    Anoop  35.0
# 2  Durgesh  35.0
# 3    Saroj   NaN

# 5. Fill Missing Values in Specific Columns with Different Methods. 
# You have the following DataFrame with missing values. 
import pandas as pd 
data = {
    'Name': ['Durgesh', 'Sanju', 'Anoop', 'Saroj'],
    'Age':[23,None, 67, None],
    'City': [None, 'Delhi', 'Ramnagar', 'Pune']
}
df = pd.DataFrame(data)

# Fill the missing values in the 'Age' column with themean age and the missing values in the 'City' column with the forward fill method.
# Filling missing values in 'Age' with mean and 'City' with forward fill
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['City'].fillna(method ='ffill', inplace=True)
print(df)
# Output: This solution uses 'fillna()' with different methods for different columns. 
# The 'Age' column is filled with the mean, and the 'City' column si filled using forward fill.