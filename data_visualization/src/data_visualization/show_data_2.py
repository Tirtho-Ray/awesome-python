import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def main () -> None:

    # ===--> Single plt <--===
    # x = [1, 2, 3, 4, 5]
    # y = [10, 20, 15, 30, 25]

    # plt.plot(x, y)
    # plt.title("My First Chart")
    # plt.show()

# ------------------------------------------------------------------------

    ## ===> Object like plt <=== 

    # x = [1, 2, 3, 4, 5]
    # y = [10, 20, 15, 30, 25]

    # fig, ax = plt.subplots()

    # ax.plot(x, y)

    # ax.set_title("My First Chart")
    # ax.set_xlabel("X Values")
    # ax.set_ylabel("Y Values")

    # plt.show()



# -------------------------------------------------------------------------
    # example 2
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

    revenue = [1000, 1500, 1300, 2000, 2500, 3000]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(
        months,
        revenue,
        color="green",
        marker="o",
        linewidth=2,
        markersize=8,
        linestyle="-"
    )

    ax.set_title("Monthly Revenue")
    ax.set_xlabel("Months")
    ax.set_ylabel("Revenue ($)")

    # ax.grid(True)
    # plt.show()




    # --------------------------------------------------------
    # Example- 3
    a = [1, 2, 3, 4, 5, 6]
    b = [10, 20, 15, 30, 25, 40]

    ax.plot(a, b, marker="o")

    ax.set_xlim(0, 7)   # X-axis range
    ax.set_ylim(0, 100) #Y-axis range

    ax.set_xticks([1, 2, 3, 4, 5, 6])        # X-axis tick positions
    ax.set_yticks([0, 10, 20, 30, 40, 50])   # Y-axis tick positions

    plt.show()


    #-------------------------------------------------------
    # Example 4
    months = ["Jan", "Feb", "Mar", "Apr", "May"]

    sales_2025 = [100, 150, 130, 200, 250]
    sales_2026 = [150, 180, 200, 250, 320]

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(months, sales_2025, marker="o", label="2025")
    ax.plot(months, sales_2026, marker="s", label="2026")

    ax.set_title("Sales Comparison")
    ax.set_xlabel("Months")
    ax.set_ylabel("Sales")

    ax.legend()
    ax.grid(True)

    plt.show()



    # -------------------------------------------------------

    ## ===> use 2 chart combine <<===
    x = [1, 2, 3, 4, 5]
    y1 = [10, 20, 15, 30, 25]
    y2 = [5, 15, 12, 22, 18]

    # fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))


    # ax1.plot(x, y1, color="blue", marker="o")
    # ax1.set_title("Chart 1: Line")
    # ax1.set_xlabel("X Values")
    # ax1.set_ylabel("Y1 Values")


    # ax2.bar(x, y2, color="green")
    # ax2.set_title("Chart 2: Bar")
    # ax2.set_xlabel("X Values")
    # ax2.set_ylabel("Y2 Values")

    # plt.tight_layout()
    # plt.show()
    

    # -----------------------------

    # 2 x 2 Grid  ==--> 
    fig, axes = plt.subplots(2, 2, figsize=(8, 6))
    axes[0, 0].plot(x, y1)   # Up left
    axes[0, 1].bar(x, y2)    # Up Right
    axes[1, 0].scatter(x, y1)# Down left
    axes[1, 1].plot(x, y2)   # Down Right


    # plt.tight_layout()
    # plt.show()


