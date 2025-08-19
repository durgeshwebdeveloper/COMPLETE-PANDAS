# DataFrame: it is a 2D data structure like a 2D array with table including rows and columns. 
import pandas as pd
data = { "calorie": [ 420, 380, 390], "duration":[50,40,45]}
durgesh = pd.DataFrame(data)
print(durgesh)   
#Output:
#        calorie  duration
# 0      420        50
# 1      380        40
# 2      390        45

# Locate row: pandas use the loc attribute to  return one or more specified row.
import pandas as pd
data = { "calorie": [ 420, 380, 390], "duration":[50,40,45]}
durgesh = pd.DataFrame(data)
print(durgesh.loc[0])     
#Output:
# calorie     420
# duration     50
# Name: 0, dtype: int64

# Example of returning row 0 and 1 
import pandas as pd
data = { "calorie": [ 420, 380, 390], "duration":[50,40,45]}
durgesh = pd.DataFrame(data)
print(durgesh.loc[[0,1]]) 
#Output:
#        calorie  duration
# 0      420        50
# 1      380        40

# Name Index : with the index arg, you can name your own index.
import pandas as pd
data = { "calorie": [ 420, 380, 390], "duration":[50,40,45]}
durgesh = pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(durgesh)    
 #Output:
#        calorie  duration
# day1      420        50
# day2      380        40
# day3      390        45

# Locate the named index : 
import pandas as pd
data = { "calorie": [ 420, 380, 390], "duration":[50,40,45]}
durgesh = pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(durgesh.loc["day2"])    
 #Output:
# calorie     380
# duration     40
# Name: day2, dtype: int64

# Output in a dataframe: 
import pandas as pd
data = { "calorie": [ 420, 380, 390], "duration":[50,40,45]}
durgesh = pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(durgesh.loc[["day1", "day2"]])  
#Output:
#       calorie  duration
# day1      420        50
# day2      380        40

# Load the data from the csv file into dataframe i.e data.csv
import pandas as pd 
fileload = pd.read_csv("data.csv")
print(fileload)     #Output:
