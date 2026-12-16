# # Various Methods of List:- 
#                         1. append
#                         2. insert
#                         3. extent
#                         4. remove
#                         5. del
#                         6. pop
#                         7. clear
#                         8. max()
#                         9. min()
#                         10. len
#                         11. concat
#                         12. multiply(repitation)
#                         13. sort
#                         14. sort(reverse=True)
#                         15. sorted(reverse=True)
#                         16. sum
#                         17. count
#                         18. sorted

# ----------------------------------------------------------------------------------------------------------------------------

l1 = [1,2,8,9,"Ansh", "Prashant",4,5,6, "Mahak", "Achal",3,7,45, "Rohit", "Kartik"]

#append → Adds an element to the end of the list.
l1.append("Harsh")
print(l1)

# insert(index, value) → Inserts an element at the specified index.
l1.insert(1,"Hari")
print(l1)

# extend → Adds all elements of another list (or iterable) to the end of the list.
l1.extend([11,13,15,"Zuheb"])
print(l1)

# pop → Removes and returns the element at the specified index.
l1.pop()
print(l1)

#max → Returns the largest element in the list.
l2 = [4,594,2325,44511,479,84614,411,451,41]
print(max(l2))

#min → Returns the smallest element in the list.
print(min(l2))

#count → Returns the number of occurrences of the specified value.
l1 = [1,2,8,9,"Ansh", "Prashant",4,5,6, "Mahak", "Achal",3,7,45, "Rohit", "Kartik",2,2,2]
print(l1.count(2))

#len → Returns the number of elements in the list.
print(len(l1))

#remove → Removes the first occurrence of the specified value.
l1 = [1,2,8,9,"Ansh", "Prashant",4,5,6, "Mahak", "Achal",3,7,45, "Rohit", "Kartik",2,2,2]
l1.remove("Rohit")
print(l1)

#sort → Sorts the original list in ascending order.
l1 = [1,2,8,9,5,4,5,63,7,45,2,2,2]
l1.sort()
print(l1)

#sort(reverse=True) → Sorts the original list in descending order.
l1.sort(reverse=True)
print(l1)

#sorted → Returns a new list sorted in ascending order without changing the original list. 
l2=sorted(l1)
print(l2)

#sorted(reverse=True) → Returns a new list sorted in descending order without changing the original
l2=sorted(l1, reverse=True)
print(l2)

#sum → Returns the sum of all numeric elements in the list.
l1 = [1,2,8,9,5,4,5,63,7,45,2,2,2]
print(sum(l1))

#clear → Removes all elements from the list.
l1 = [1,2,8,9,5,4,5,63,7,45,2,2,2]
l1.clear()
print(l1)

#concat → Combines two lists into a new list.
list1 = [1,2,3,4,5,6]
list2 = [7,8,9,10,11,12]
print(list1 + list2)

#multiply → Repeats the list a specified number of times.
list1 = [1,2,3,4,5,6]
print(list1*3)

#del → Deletes a variable or an element/slice from a list.
del l1