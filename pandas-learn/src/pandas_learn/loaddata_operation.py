from pathlib import Path
import pandas as pd
import requests


def main() -> None:
    # print("hello panda")

    csv_path = Path(__file__).resolve().parent / "data" / "sales.csv"

    df = pd.read_csv(csv_path,usecols=["customer","product"]) # only customer  and product show
    df = pd.read_csv(csv_path,nrows=3)  # load only 3 data 
    df = pd.read_csv(csv_path,sep=",")  # separate by , 



    # load data from Api 

    res = requests.get( "https://jsonplaceholder.typicode.com/users", timeout=15)

    res.raise_for_status()

    data = res.json()

    df = pd.DataFrame(data)

    # print(df.head)
    # print(df.shape)
    # print(df.info)
    # print(df.describe)

    # print(df.memory_usage(deep=True).sum())
    # print(df.duplicated().sum())
    name = df[["email","website","phone"]]
    # print(df.head)
    result = df.loc[df["id"] > 4]
    # print(result)





# - requests.get() → API request.
# - response.json() → JSON data Python objects -  convert.
# - pd.DataFrame() → DataFrame make .
# - raise_for_status() → HTTP error occur exception raise .




# Parameter	Purpose
# filepath	File location
# sep	        Column separator
# encoding	Text encoding
# header	    Which row contains column names
# index_col	Which column becomes index
# usecols 	Load only selected columns
# nrows	    Load a limited number of rows
# skiprows	Skip initial rows


    # print(df)



# ============================ Example  =======================

    df = pd.DataFrame({
        "customer": [
            "Rahim", "Karim", "John",
            "Alex", "David", "Sam"
        ],
        "product": [
            "Laptop", "Mouse", "Keyboard",
            "Monitor", "Laptop", "Mouse"
        ],
        "price": [
            60000, 800, 1500,
            12000, 65000, 900
        ],
        "quantity": [1, 2, 1, 2, 1, 3],
        "city": [
            "Dhaka", "Delhi", "Mumbai",
            "Dhaka", "Kolkata", "Delhi"
        ]
    })

    result = df.loc[df["price"] >1000]

    # print(df.head()) #// top 5 value 
    # print(df.tail()) #// last 5 value 
    # print(df.sample())#  // random value 
    # print(df.info()) #// show information 
    # print(df.describe())# // discribe the full values 
    # print (df.nunique( ))#  # show what is what value check duplication 

    # print(result)

    # ----------------------------------------------------------------------------------------------------




    



 













