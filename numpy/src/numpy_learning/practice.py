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

# print(np.sqrt(time))


# shape 

matrix  = np.array([10, 20, 30, 40, 50, 60])

# print(matrix.shape) # shape the or count then element 
# print(matrix.reshape(2,3))  # reshape a array for convert 1d into 2d 

data  = np.arange(12)
# print(data.reshape(3,-1))

arr = np.array([[1,2,3,4],[1,2,3,4]])

# print(arr.flatten()) # convert 2d into 1 d arr
# print(arr.ravel()) # convert 2d into 1 d arr

#  flatten() and ravel() -> difference 
# Feature	flatten()	    ravel()
# Output	1D	1D
# Copy	    Always copy 	View if possible
# Memory	New memory	    May share memory


# ------------------------------------------------------------------------

# =======================>> Basic aggregation ==========  >>

sales = np.array([100, 200, 150, 300, 250])

# print(np.sum(sales))     # 1000  // add all value 
# print(np.mean(sales))    # 200.0  // average
# print(np.median(sales))  # 200.0 //  middle value
# print(np.min(sales))     # 100  // max value 
# print(np.max(sales))     # 300  // min value 

# -------------------------------------------------------------------------


# =========================== NumPy Random & Probability ===================

rng = np.random.default_rng()
# print(rng.random())
# print(rng.random(5))

ages = rng.integers(18, 60, size=10) # random 1 d with range  value 
data = rng.integers(1, 100, size=(3, 4)) # random 2d with range

# print(ages)

# - 18 → Minimum inclusive।
# - 60 → Maximum exclusive।
# - size=10 → 10 number generate 



# Random seed =====>

ran = np.random.default_rng(30)
# print(ran.integers(1,100, size=5))

users = np.array([
    "user1", "user2", "user3", "user4", "user5",
    "user6", "user7", "user8", "user9", "user10"
])

rang = np.random.default_rng(42)
selector = rang.choice(users,size=5,replace=False )
# print(selector)
# - choice() → Randomly select 
# - size=5 → 5 user।
# - replace=False → same user again dont select   -> if true its come repeated 

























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