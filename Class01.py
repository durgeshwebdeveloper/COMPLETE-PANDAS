# Working with Pandas 
# Importing Pandas, Pandas Overview, Working with Series

# 1. Importing Pandas: How to import the Pandas library?
# How do yoy import the Pandas library in Python?
#Importing the Pandas 
import pandas as pd 
#Output: The line imports the Pandas Library and assigns the alias 'pd' to it, making it easier to call its function.

# 2. Creating  a Pandas Series: Creating a Series from a list.
# Create a Pandas Series from the following list of  integers: '[10, 20, 30, 40, 50]'
import pandas as pd 
# Creating a Series from a list 
data = [10, 20, 30, 40, 50] 
series = pd.Series(data)
print(series)
# Output:This creates a Series with the data and automatically generated index starting from 0. 
# 0    10
# 1    20
# 2    30
# 3    40
# 4    50
# dtype: int64

# 3. Accessing elements in a Series: Selecting a specific element. 
# Given the following Pandas Series, retrieve the element with index label 'b'. 
import pandas as pd 
data = {'a':100, 'b':200, 'c':300, 'd':400}
series = pd.Series(data)
# Selecting the element with index 'b'
element_b = series['b']
print(element_b)   
# Output: This retrieve the vale corresponding to index 'b'.   => 200

# 4. Pandas Overview: Checking the basic information about a Series 
# Given the following Pandas Series, display the basic information such as index, dtype, and values.
import pandas as pd 
data = [10, 20, 30, 40, 50]
series = pd.Series(data)
# Checking the basic information 
print("Index: ", series.index)      # Output:  Index:  RangeIndex(start=0, stop=5, step=1)
print("Data Type: ", series.dtypes)   # Output: Data Type:  int64
print("Values: ", series.values)   # Output: Values:  [10 20 30 40 50]
# Output: This provides a quick overview of the Series, including its index, dtata type, and values.

# 5. Performing operations on a Series: Applying arithematic operations
import pandas as pd 
series = pd.Series([1,2,3,4,5])
# Multiplying each element by 2 
multiplies_series = series * 2
print(multiplies_series)
# Output: This is multiplies each elemetn in the Series by 2.
# 0     2
# 1     4
# 2     6
# 3     8
# 4    10
# dtype: int64

# These examples cover basic operations related to importing Pandas, creating and working with Series, accessing elements, and performing 
# arithmetc operations in Pandas.