lis=[]
n=int(input("Enter number of elements :"))
for i in range(n):
    element=input(f"Enter element {i+1}:")
    lis.append(element)
print("After creation :",lis)
new_element=input("Enter new element to append:")
lis.append(new_element)
print("After appending :",lis)
rem_element=input("Enter element to be removed:")
lis.remove(rem_element)
print("After removing :",lis)


