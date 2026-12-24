import matplotlib.pyplot as plt
import numpy as np
import pandas as pd 

def main () -> None:
    print("plot")

    x = [ 1, 2, 3, 4, 5 ] 
    y = [ 1, 2, 3, 4, 5 ] 

    # plt.plot(x,y)


     # real data
    movies = ["A","B","C","D","E","F"]
    year = [1,2,3,4,5,6]
    revenue =[100,120,150,300,400,800]
    revenue_non_oscar =[110,140,110,600,100,900]

    

    plt.plot(
        year,
        revenue , 

        #Style
        color="red",
        marker="o",
        linestyle="-.",
        linewidth=2,
        )
    plt.plot(year,revenue_non_oscar)  # This is main plot 
    plt.title("This in movie data ")  # this is title of the chart 
    plt.xlabel("Year")                # show x label
    plt.ylabel("revenue")             # show y label 
    plt.legend()
    plt.grid(True)                  # show the line 
    plt.show()                        # This is show data