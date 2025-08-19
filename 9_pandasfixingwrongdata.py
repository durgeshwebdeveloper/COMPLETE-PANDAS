# Wrong Data : it's only a wrong data 

# Loading and Reading the original dataframe 
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
print(durgesh.to_string())

# Here we will set "Duration" = 45 in row 7 : 
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
durgesh.loc[7, 'Duration'] = 45
print(durgesh.to_string())

# For larger data set : Now here we will loop through all the values in "Duration" column , if the value is higher than 120.
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
for i in durgesh.index:
    if  durgesh.loc[i, "Duration"] > 120:
        durgesh.loc[i, "Duration"] = 120
print(durgesh.to_string())

# You can also remove the rows for wrong data in larger database:
import pandas as pd 
durgesh = pd.read_csv('dirtydata.csv')
for i in durgesh.index:
    if durgesh.loc[i, "Duration"]  > 120:
        durgesh.drop(i, inplace = True)
print(durgesh.to_string())