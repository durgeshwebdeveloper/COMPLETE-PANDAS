# A Pandas series is like a column in a table. It is 1D array which holds data of any type.
# Here we will create a simple pandas series 

import pandas as pd
durgesh = [1,7,2]
durgeshnew= pd.Series(durgesh)
print(durgeshnew)    #Output:0    1
                      #      1    7 
                      #      2    2
                      # dtype: int64

# Labelling - label can be use to access a specified value.
import pandas as pd 
durgesh = [1,7,2]
durgeshnew = pd.Series(durgesh)
print(durgeshnew[0])   #Output: 1

# With create label you can create your own name labels: 
import pandas as pd 
durgesh = [1,7,2]
durgeshnew = pd.Series(durgesh , index = ["x", "y", "z"])
print(durgeshnew)     #Output:    1
                      #      y    7 
                      #      z    2
                      #dtype: int64

# Labelling - label can be use to access a specified value.(after creating own label)
import pandas as pd 
durgesh = [1,7,2]
durgeshnew = pd.Series(durgesh , index = ["x", "y", "z"])
print(durgeshnew["x"])    #Output: 1

# You can also use a key or value object like a dictionay, when creating a series.

# Here we will create a simple pandas series from a dictionary.
import pandas as pd 
calorie = {"day1": 420, "day2":380, "day3": 390}
durgeshnew = pd.Series(calorie)
print(durgeshnew)     #Output: day1    420
                            #  day2    380
                            #  day3    390
                            # dtype: int64

# Now we will create a series using only data from day1 and day 2 
import pandas as pd 
calorie = {"day1": 420, "day2":380, "day3": 390}
result = pd.Series(calorie, index = ["day1", "day2"])
print(result)     #Output:   day1    420
                        #    day2    380
                        # dtype: int64

# DataFrame : Data sets in pandas are usually multidimensional tables,, and ther are called DataFrames.
# Series arelike columns and  DataFrames is the whole table.

# We  will now create a dataframe from 2 series.
import pandas as pd 
durgesh = {"calorie": [420, 380, 390], 'duration': [50, 40, 45]}
durgeshnew = pd.DataFrame(durgesh)
print(durgeshnew)    #Output:   calorie  duration
                         #      0  420        50 
                         #      1  380        40
                         #      2  390        45
