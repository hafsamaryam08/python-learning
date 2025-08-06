motorbikes = ['V4R', 'HP4', 'R1M', 'Ninja H2', 'Ninja H2R']
print(motorbikes)
print(motorbikes[0], motorbikes[3])
print(motorbikes[0]) 
print(motorbikes[3])
print(motorbikes[-1]) 
print(motorbikes[-3])
msg = f"He likes {motorbikes[-1]}"
print(msg, "\n\n")


frnds = ['Manooor', 'Moriyom', 'Zuna', 'Komalu']
print(frnds[3])
msg = f"Hey {frnds[-1]} wassup!"
print(msg)
print(frnds)
frnds[0] = 'Hafsa'
print(frnds)
frnds.append('someone')
print(frnds, "\n\n")


skribbl = []
skribbl.append('peekabooo')
skribbl.append('someone')
print(skribbl)
skribbl.insert(0, 'mitsuha')
print(skribbl)
del skribbl[0]
print(skribbl)
popped_skribbl = skribbl.pop()
print(skribbl)
print(popped_skribbl)
print(f"{popped_skribbl} is rb.", "\n")

skribbl = ['peekabooo', 'someone', 'mitsuha']
print(skribbl)
popped_skribbl = skribbl.pop(0)
print(skribbl)
print(popped_skribbl, "\n")

skribbl = ['peekabooo', 'someone', 'mitsuha', 'tutu']
skribbl.remove('tutu')
print(skribbl, "\n")

skribbl = ['peekabooo', 'someone', 'mitsuha', 'tutu']
player = 'tutu'
skribbl.remove(player)
skribbl.remove(0)
print(f"{player} left the game.", "\n\n")


# try it yourself
guests = ['g1', 'g2', 'g3']
msg = "Hey {}! Are u coming to the dinner tonight?"
print(msg.format(guests[0]))
print(msg.format(guests[1]))
print(msg.format(guests[2]), "\n")

print(f'Sadly {guests[0]} cannot make it!')
popped_guest = guests.pop(0)
guests.insert(0, 'g5')
print(guests)
print(msg.format(guests[0]))
print(msg.format(guests[1]))
print(msg.format(guests[2]), "\n")

msg0 = 'I found a bigger dinner table.'
print(msg0)
guests.insert(0, 'g0')
mid = len(guests) // 2
guests.insert(mid, 'g6')
guests.append('g7')
print(guests, "\n")

msg1 = 'Sorry I can invite only 2 people.'
print(msg1)
print(f'Sorry {guests.pop()} I cannot invite u.')
print(f'Sorry {guests.pop()} I cannot invite u.')
print(f'Sorry {guests.pop()} I cannot invite u.')
print(f'Sorry {guests.pop()} I cannot invite u.')
# while len(guests) > 2:
#     print(f"Sorry {guests.pop()} I cannot invite you.")
print(guests)
print(msg.format(guests[0]))
print(msg.format(guests[1]))
del guests[0]
del guests[0]
print(guests)