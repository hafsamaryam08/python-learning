#creating a list
list = []
print(list)

#list of numbers
list = [10, 20, 30]
print(list)

#list of strings
list = ["Geeks", "For", "Geeks"] 
print(list[2])

#multi dimensional list
list = [['Geeks', 'For'], ['Geeks']] 
print(list)

list = [1, 2, 4, 4, 3, 3, 3, 6, 5] 
print(list)

list = [1, 2, 'Geeks', 4, 'For', 6, 'Geeks'] 
print(list)

#size of list
list = [10, 20, 30]
print(len(list))


#append()
#adding/appending elements in list
list = []
list.append(11)
list.append(22)
list.append(33)
print(list)

#addition using iteration
for i in range(1, 4): 
    list.append(i)
    list.append(10) 
print(list)
#adding tuples to list
list.append((5, 6))
print(list)
#adding list to a list
list2 = ['For', 'Geeks'] 
list.append(list2)
print(list)


#insert()
list = [1,2,3,4] 
print(list) 
list.insert(3, 12)
print(list)
list.insert(8, 13)
print(list)
list.insert(0, 'Geeks')
print(list)


#extend()
list = [1,2,3,4] 
print(list) 
list.extend([8, 'Geeks', 'Always']) 
print(list) 