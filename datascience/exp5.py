import numpy as np
elements=[]
n=int(input("Enter number of elements:"))
for i in range(n):
    Value=int(input(f"Enter element{i+1}:"))
    elements.append(Value)
arr=np.array(elements)
print("Created array :",arr)
#slicing
print("Array elements from 1 to 3:",arr[0:4])
#interger array indexing
indices=[0,2]
print("Integer indexing:",arr[indices])
#Boolean Indexing
print("Elements grater than 15:",arr[arr>15])
#Basic operations
print("Arr+2",arr+2)
print("Arr*2",arr*2)
print("Array mean:",np.mean(arr))
print("Array sum:",np.sum(arr))
