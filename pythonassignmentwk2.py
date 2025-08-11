# Step 1: Create an empty list
my_list = []

# Step 2: Append elements to my list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# step 3:
my_list.insert(1,15)

# step 4: Extend my_list wuth another list
my_list.extend([50,60,70])

# Step 5: Remove the last element
my_list.pop(-1)

# Step 6: Sort my_list in ascending order
my_list.sort()

# Step 7: Find and print the index of the value 30
index_of_30 = my_list.index(30)
print("Index of 30:",index_of_30)
# Step 8: Print the final list
print("Final list:,my_list") 