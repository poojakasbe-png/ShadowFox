justice_league=["Superman", "Batman", "WonderWoman", "Flash", "Aquaman", "Green Lantern"]
print("----- Initial Justice League -----")
print(justice_league)

# 1.  Calculate the number of members in the Justice League. 
num_of_members=len(justice_league)
print("Number of members in the Justice League :",num_of_members)

# 2. Batman recruited Batgirl and Nightwing as new members. Add them to your list.
justice_league.extend(["Batgirl","Nightwing"])
print(justice_league)

# 3. Wonder Woman is now the leader of the Justice League. Move her to the beginning of the list. 
justice_league.remove("WonderWoman")
print(justice_league)
justice_league.insert(0,"Wonder Woman")
print(justice_league)

# 4. Aquaman and Flash are having conflicts, and you need to separate them. Choose either "Green Lantern" or "Superman" and move them in between Aquaman and Flash. 
justice_league.remove("Superman")
justice_league.insert(3,"Superman")
print(justice_league)

#  5. The Justice League faced a crisis, and Superman decided to assemble a new team. Replace the existing list with the following new members: "Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow". 
new_members = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
justice_league=new_members
print(justice_league)

# 6. Sort the Justice League alphabetically. The hero at the 0th index will become the new leader.
justice_league.sort()
print(justice_league)

new_leader=justice_league[0]
print("New Leader is :",new_leader)
