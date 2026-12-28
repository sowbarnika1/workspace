import numpy as np

transaction = np.array([100,200,300,400,500,600,700,800,900,1000])
Large_transaction = transaction[transaction > 300]
print("Large transaction is: ",Large_transaction)
mul_transaction = transaction * 2
print("Vectorized transaction is: ", mul_transaction)
print("Transaction shape is: ",transaction.shape)
print("square of transaction is: ",np.square(transaction))
print("Square root of transaction is: ",np.sqrt(transaction))
print("Mean of transaction is: ",np.mean(transaction))
print("Standard deviation of transaction is: ",np.std(transaction))
print("Minimum of transaction is: ",np.min(transaction))
print("Maximum of transaction is: ",np.max(transaction))
print("increase 10% of transaction is: ",transaction + (transaction * 10 / 100))

data = np.array([[101,100],[102,300],[103,400]])
print(data)
print("Data shape is: ",data.shape)
print("Data dimension is: ",data.ndim)
print("Data size is: ",data.size)
print("Data of id: ",data[:,0])
print("Data of amount: ",data[:,1])

newarray=np.reshape(data,(1,2,3))
print("reshare array",newarray)
print("Data dimension is: ",newarray.ndim)

##################Indexing and slicing#####################
print("First row of data is: ",transaction[0])
print("Last row of data is: ",transaction[-1])
print("Slicling of data is: ",transaction[2:5])
print("Slicling of data from Reverse: ",transaction[-7:-3])
print("Slicling of data by skipping indexes: ",transaction[0::2])

######## Matrix multiplication using numpy ############
matrix1 = np.array([[1,2],
                    [3,4]])
matrix2 = np.array([[5,6],
                    [7,8]])
result = np.dot(matrix1, matrix2)
print("Matrix multiplication result is: ", result)