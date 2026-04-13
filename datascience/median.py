n=int(input("Enter number of observations:"))
data=[]
for i in range(n):
    value=float(input(f"Enter value {i+1}:"))
    data.append(value)
data.sort()
if n%2!=0:
    median=data[n//2]
else:
    median=(data[n//2-1]+data[n//2])/2
print("median=",median)