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

# print(result)



# print(result.loc[0])
# print(result.loc[[0,2]])  # index dataset 




# seres vs dataFrame

# 1: series is one dimaintaional  array
# 2: Dataframe is 2 dimensional array

# ------------------------------------------------------------------------------


# Exmaple 

employees = {
    "name": ["Rahim", "Karim", "John", "Alex"],
    "age": [25, 28, 30, 24],
    "department": ["Backend", "Frontend", "Backend", "DevOps"],
    "salary": [40000, 50000, 60000, 35000]
}

df = pd.DataFrame(employees)


result = df["age"]  # its print only age 
result = df[["age"]] # Its print all ages 

dep = df[["department","salary"]]

# print(df)
# print(result)
# print(dep)

#  == -> Operation 
# print(df.shape)
# print(df.columns)
# print(df.index)
# print(df.dtypes)(4, 4)
# Index(['name', 'age', 'department', 'salary'], dtype='str')
# RangeIndex(start=0, stop=4, step=1)
# name            str
# age           int64
# department      str
# salary        int64
# dtype: object
# [['Rahim' 25 'Backend' 40000]
#  ['Karim' 28 'Frontend' 50000]
#  ['John' 30 'Backend' 60000]
#  ['Alex' 24 'DevOps' 35000]]

# print(df.values)

# Definition
# shape 	Number of rows and columns
# columns	Column names
# index	    Row indexes
# dtypes	Data type of each column
# values	Underlying values as an array


#=== --> Output 

# (4, 4)
# Index(['name', 'age', 'department', 'salary'], dtype='str')
# RangeIndex(start=0, stop=4, step=1)
# name            str
# age           int64
# department      str
# salary        int64
# dtype: object
# [['Rahim' 25 'Backend' 40000]
#  ['Karim' 28 'Frontend' 50000]
#  ['John' 30 'Backend' 60000]
#  ['Alex' 24 'DevOps' 35000]]

# =========================================================================
#                   indexing 
# =========================================================================


df = pd.DataFrame({
    "name": ["Rahim", "Karim", "John"],
    "salary": [40000, 50000, 60000]
}, index=["emp1", "emp2", "emp3"])

# Pandas has two important accessors:
# - loc → Label-based selection.
# - iloc → Position-based selection.

#print(df.loc["emp1"])  # label base 
#print (df.iloc[1])     # position base as like array index base 

 
#  =========================================================================
#                       exercise
#  =========================================================================



# 1. Create a Series containing only employee salaries.
# 2. Find the average salary.
# 3. Select only the name and department columns.
# 4. Find the employee at index position 2.
# 5. Find the number of rows and columns.
# 6. Print the data types of every column.


data = {
    "name": ["Rahim", "Karim", "John", "Alex", "David"],
    "age": [25, 28, 30, 24, 32],
    "department": [
        "Backend",
        "Frontend",
        "Backend",
        "DevOps",
        "Frontend"
    ],
    "salary": [40000, 50000, 60000, 35000, 70000]
}


df = pd.DataFrame(data)


# 1: -> Series 
se = df["salary"]

avg_salary = df["salary"].mean()   # mean is find the average 

name_department = df[["name","department"]]

ind_position_2 = df.iloc[2]

find_row_column = df.shape

data_type_every_column = df.dtypes

# print(df)
# print(se)pd.Series([])
# print(avg_salary)
# print(name_department)
# print(ind_position_2)
# print(find_row_column)
# print(data_type_every_column)


# ===>   ++++++++++++++++++++++++++++++++++++++ Next phase ++++++++++++++++++++++++++++++
















def main ():
    print()