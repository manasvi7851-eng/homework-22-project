import array as a
my_array = a.array("i",[1,3,5,3,7,9,3])
for i in range(3):
    print(my_array[i])
print(f"Count of three in array is {my_array.count(3)}")