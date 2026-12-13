from pathlib import Path
import pandas as pd


def main() -> None:
    # print("hello panda")

    csv_path = Path(__file__).resolve().parent / "data" / "sales.csv"

    df = pd.read_csv(csv_path,usecols=["customer","product"]) # only customer  and product show
    df = pd.read_csv(csv_path,nrows=3)  # load only 3 data 
    df = pd.read_csv(csv_path,sep=",")  # separate by , 

# Parameter	Purpose
# filepath	File location
# sep	        Column separator
# encoding	Text encoding
# header	    Which row contains column names
# index_col	Which column becomes index
# usecols 	Load only selected columns
# nrows	    Load a limited number of rows
# skiprows	Skip initial rows


    print(df)













