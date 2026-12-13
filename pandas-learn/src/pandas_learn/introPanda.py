import pandas as pd 


a = [1,2,3,4,5,]

# result  = pd.Series(a)
series_result  = pd.Series(a,index=["a","b","c","d","e"])     # serries change the show 0,1,2,3 index to custom your choose ( example here we use a,b,c .......)

# a    1
# b    2
# c    3
# d    4
# e    5
# dtype: int64

# print ( series_result )

# print(result["b"])  # only custom name index print 

# example 
calories = {"day1":100,
            "day2":200,
            "day3":300
            }

cal_result = pd.Series(calories)

# print(cal_result)


dataset  = {
    'Name':["Ray","Trex","sam"],
    'Roll' : [1,2,3]
}

result  = pd.DataFrame(dataset)

print(result)



print(result.loc[0])
print(result.loc[[0,2]])  # index dataset 




# seres vs dataFrame

# 1: series is one dimaintaional  array
# 2: Dataframe is 2 dimensional array

# ------------------------------------------------------------------------------



def main ():
    print()