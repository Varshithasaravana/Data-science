import numpy as np
import statistics
n=int(input("Enter number elements:"))
lis=[]
for i in range(n):
    value=int(input("Enter value as intergers: "))
    lis.append(value)
arr=np.array(lis)
mean=np.mean(arr)
median=np.median(arr)
mode=statistics.mode(arr)
varience=np.var(arr)
std_deviation=np.std(arr)
print("Mean=",mean)
print("Median=",median)
print("Mode=",mode)
print("Varience=",varience)
print("Standard Deviation:",std_deviation)