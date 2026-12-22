import pandas as pd 
import numpy as np

def main() -> None :

    df = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105],
    "product": [
        "Laptop", "Mouse", "Keyboard",
        "Monitor", "Mobile"
    ],
    "price": [60000, 800, 1500, 12000, 25000],
    "quantity": [1, 3, 2, 1, 2],
    "discount": [10, 0, 5, 10, 15]
    })

    # - Calculate total price.
    # - Calculate discounted price.
    # - Create profit column.
    # - Remove unnecessary columns.

    total_price = df["price"].sum()
    df["total"] = df["price"] * df["discount"]
    # print(total_price)
    # print(df)


    # -> New data insert into table  
    # df.insert(position, column_name, values)

    df.insert(2,"category",["Electronics", "Accessories", "Accessories",
     "Electronics", "Electronics"])


    # -> incise price 10%

    df["price"] = df["price"] *10

    # update  only laptop value 

    df.loc[df["product"] =="Laptop","price"] = 90


    # -> Regular and premium base on price 

    df["customer_type"] = "Regular" 
    df.loc[df["price"] * df["quantity"] > 5000,"customer_type"] ="Premium"

    # Drop column 
    df = df.drop(columns=["customer_type","discount"])
    df = df.drop(index=[0, 2])  # index base


    # -> rename column 

    df = df.rename(
        columns={"product" :"product_name",
                 "price" : "produce_price"
                 }
    )

    # "df[""new""] = ..."	Add/update column
    # df.insert()	Insert at a position
    # df.loc[]	Conditional updates
    # df.drop()	Delete rows/columns
    # df.rename()	Rename columns
    # df.assign()	Create transformed DataFrame
    # np.where()	Conditional values

    # print(df)











# ============================== Data filter and cleaning   ================================ 


df = pd.DataFrame({
    "employee": ["Rahim", "Karim", "John", "Alex"],
    "salary": [30000, 45000, 60000, 25000],
    "bonus": [3000, 5000, 8000, 2000],
    "department": [
        "Backend", "Frontend", "Backend", "DevOps"
    ]
})

# Create a new column named total_salary = salary + bonus.
df["total_salary"] = df["salary"] + df["bonus"]

# Create a new column named annual_salary = salary × 12.
df["annual_salary"] = df["salary"] * 12

# Increase salary by 10% for Backend employees only.
df.loc[df["department"] == "Backend", "salary"] *= 1.1

df["Developer_Type"] = "Junior"
df.loc[df["salary"] > 50000 ,"Developer_Type"] ="Senior"


df = df.rename(
    columns={
        "employee" : "employee_name"
    }
)

df = df.drop(columns="bonus")




#  >> ======================= Filtering =================== << 



df = pd.DataFrame({
    "name": ["Rahim", "Karim", "John", "Alex"],
    "age": [25, np.nan, 30, np.nan],
    "salary": [40000, 50000, np.nan, 60000],
    "city": ["Dhaka", None, "Mumbai", "Delhi"]
})

#     name   age   salary    city
# 0  Rahim  25.0  40000.0   Dhaka
# 1  Karim   NaN  50000.0     NaN
# 2   John  30.0      NaN  Mumbai
# 3   Alex   NaN  60000.0   Delhi


# why we need filter 
# -> Filtering need because data is not ready for train , 
# -> here have garbage value and none and duplicated value . 
# -> Use this data we need first filter this data then we cam use it 

## ===-> Operation

# 1: Detect Missing Values — isna()
#     name    age  salary   city
# 0  False  False   False  False
# 1  False   True   False   True
# 2  False  False    True  False
# 3  False   True   False  False

# print(df.isna()) # -> True mean missing value 

# 2: Count missing value 
# print(df.isna().sum()) # -> Show total 
# name      0
# age       2
# salary    1
# city      1
# dtype: int64

print(df)

