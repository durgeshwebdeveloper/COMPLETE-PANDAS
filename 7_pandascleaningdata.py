# Cleaning Data : it mans fixing the bad data in your data set. Bad data could be : 
# empty cell, data in a wrong format, duplicate data and wrong data. 

# Empty Cell : it willl give you wrong result always, we will have to remove the rows always that contain the bad data.
# Loading and reading the original dataframe. 
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
print(durgesh.to_string())

# Here we will return a new data frame with no empty cell. 
import pandas as pd 
durgesh   = pd.read_csv('dirtydata.csv')
durgeshnew = durgesh.dropna()
print(durgeshnew.to_string())

# If at any case you want to change the original dataframe. Then use the inplace = True argument.
#  It will remove the rows containing the NULL(NaN) values.
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
durgesh.dropna(inplace = True)
print(durgesh.to_string())

# Replacing the empty value: We will use the fillna() method which will allows us to replace the empty cell with a value. 
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
durgesh.fillna(130,inplace = True)
print(durgesh.to_string())

# To replace only the empty value for one column, you need to specify the column name. 
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
durgesh["Calories"].fillna(130, inplace = True)
print(durgesh.to_string())

# Here we can also replace the empty cell using mean(), median and mode().

# Calculate the MEAN and replace the empty values with it.
import pandas as pd
durgesh = pd.read_csv('dirtydata.csv')
x = durgesh["Calories"].mean()
durgesh["Calories"].fillna(x, inplace = True)
print(durgesh.to_string())

# Calculate the MEDIAN and replace anyempty values in it.
import pandas as pd
durgesh = pd.read_csv('dirtydata.csv')
x = durgesh["Calories"].median()
durgesh["Calories"].fillna(x, inplace = True)
print(durgesh.to_string())

# Calculate the MODE and replace the empty cell with it. 
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
x = durgesh["Calories"].mode()[0]
durgesh["Calories"].fillna(x, inplace = True)
print(durgesh.to_string())
