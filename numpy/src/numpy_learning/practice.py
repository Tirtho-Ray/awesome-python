import numpy as np

# price = np.array([1,2,3,4,5]) # numpy array 

# number  = np.arange(1,100)  # print 1 to 100

# num = np.arange(1,30,10)

# zero_vec = np.zeros(4, dtype=int)          # [0 0 0 0]
# zero_grid = np.zeros((2, 3))               # 2x3 float64 zeros 2 d array

# linear_vals = np.linspace(0, 1, 5)         # [0.   0.25 0.5  0.75 1.  ]
# open_end = np.linspace(0, 10, 4, endpoint=False)  # [0.  2.5 5.  7.5]


# ///Array Properties
# shape, size, ndim, dtype.

# a1 = np.array([[1,2,3,4],[1,2,3,4]])




# sales = np.array([
#     [100, 200, 300],
#     [150, 250, 350],
#     [120, 220, 320]
# ], dtype=np.float32)

# print("Shape:", sales.shape)
# print("Dimensions:", sales.ndim)
# print("Total elements:", sales.size)
# print("Data type:", sales.dtype)
# print("Memory per element:", sales.itemsize)
# print("Total array memory:", sales.nbytes)


# =================================  Indexing & Slicing   =========================
# = > Indexing & Slicing
# Access, update, select data.
# = > Array Operations
# Arithmetic, broadcasting, vectorization.

prices = np.array([100, 200, 300, 400])
prices[1] = 250
# print(prices)

# array =[start,stop,step]
# Slicing
num = np.array([1,2,3,4,5,6,7])
#print(num[:3])      # slice first 3
#print(num[2:])      # slice from index 2
#print(num[::2])     # every second element 
#print(num[::-1])    # reverse array

# ------------------------------ 2d Array index and slicing -------------------
sales = np.array([
                 [100,200,300],
                 [400,500,600],
                 [700,800,900]
                 ])

# array[row_start:row_stop, column_start:column_stop]

# print(sales[0,1])       # Row 0 column 1  -> 200
# print(sales[:,1])       #  Print 2 number all col
# print(sales[::1,::2])


# ==============================  NumPy Array Operations  ==========================  >>


a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 6, 8])

price = np.array([1,2,3,4,5])



# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)

# print(price + 10)  # each element addition 10 
# print(price*10)

# ------------- Broadcast

# c = np.array([[1,2,3,4][1,2,3,4]])
d = np.array([1,2,3])

# print(a+b)  # need same damnation 

# ------------------------ Universal Functions (ufuncs)

time = np.array([1,2,3,4])

# np.sqrt()	Square root
# np.square()	Square
# np.abs()	Absolute value
# np.round()	Round numbers
# np.log()	Natural logarithm
# np.exp()	Exponential

print(np.sqrt(time))





























def main ():
    # print(price)
    # print(num)
    # print(zero_vec)
    # print(zero_grid)
    # print(linear_vals)
    # print(open_end)
    # print(a1.ndim)
    # price(prices)
    print()







# if __name__ == "__main__":
#     main()