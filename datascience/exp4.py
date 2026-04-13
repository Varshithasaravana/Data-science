d={}
n=int(input("Enter number of key-value pairs:"))
for i in range(n):
    key=input("Enter key:")
    value=input("Enter value:")
    d[key]=value
print("After creation:",d)
update_key=input("Enter key to be update:")
update_value=input("Enter value for updating key:")
d[update_key]=update_value
print("After updating:",d)
remove_key=input("Enter key to be removed:")
del d[remove_key]
print("Dictionary after removing",d)


