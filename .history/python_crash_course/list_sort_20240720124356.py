colors = ['red', 'blue', 'green', 'black']
print(colors) # original order
colors.sort() # sort alphabetically (permanently)
print(colors)

colors = ['red', 'blue', 'green', 'black']
colors.sort(reverse = True) # sort reverse alphabetically (permanently)
print(colors)

colors = ['red', 'blue', 'green', 'black']
print(sorted(colors)) # sort alphabetically (temporarily)
print(colors) # again original order

colors = ['red', 'blue', 'green', 'black']
print(sorted(colors, reverse = True)) # sort reverse alphabetically (temporarily)
print(colors) # again original order

colors = ['red', 'blue', 'green', 'black']
colors.reverse() # doesn’t sort backward alphabetically; it simply reverses the order of list (permanently)
print(colors) 


# finding length of list
colors = ['red', 'blue', 'green', 'black']
print(len(colors))


# try it yourself
places = ['korea', 'germany', 'switzerland', 'italy', 'scotland']
print(places)
print(sorted(places))
print(places)
print(sorted(places, reverse = True))
print(places)
places.reverse()
print(places)
places.reverse()
print(places)
places.sort()
print(places)
places.sort(reverse = True)
print(places)


guests = ['g0', 'g5', 'g6', 'g2', 'g3', 'g7'] 
length = len(guests)
msg = f"{length} people are invited to dinner."
print(msg)

print(guests[-1]) # returns last item in list
print(guests[6]) # index error