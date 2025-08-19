# Data in a wrong format: to fix this problem, there are 2 ways => removing the rows or convert all the cells in the same format. 

# Loading and Reading the original dataframe 
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
print(durgesh.to_string())

# Now let's try to convert all the cells in the date column into dates. via to_datetime()
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
durgesh["Date"]= pd.to_datetime(durgesh['Date'],errors = 'coerce')
print(durgesh.to_string())

# Here now we will remove the rows with a NULL value in the 'Date' column.
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
durgesh['Date'] = pd.to_datetime(durgesh['Date'],errors = 'coerce')
durgesh.dropna(subset = ['Date'], inplace = True)
print(durgesh.to_string())