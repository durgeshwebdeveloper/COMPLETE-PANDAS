# Removing the duplicate values : 1st you need to discover the duplicate values via duplicated() method.

# Loading and Reading the original dataframe
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
print(durgesh.to_string())

# Retruns True for every row that is duplicate otherwise return False: 
import pandas as pd
durgesh = pd.read_csv('dirtydata.csv')
print(durgesh.duplicated())

# Removing the duplicate from the data set, via drop_duplicated()
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
durgesh.drop_duplicates(inplace=True)
print(durgesh.to_string())