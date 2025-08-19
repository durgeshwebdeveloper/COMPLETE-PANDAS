# Viewing the data : One of the most used method for a quick overview of the dataframe is the head() method. 
# This method returns the headers and a specified number of rows.
# Here we will print the 1st 10 rows in the dataframe.
import pandas as pd
durgesh   = pd.read_csv('data.csv')
print(durgesh.head(10))

# Here we will print the last 10 rows in the dataframe.
import pandas as pd 
durgesh = pd.read_csv('data.csv')
print(durgesh.tail(10))

# What if you want the information about the data in the dataframe : via info()
import pandas as pd 
df = pd.read_csv('data.csv')
print(df.info())