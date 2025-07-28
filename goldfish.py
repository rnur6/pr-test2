# Name: Ridwan Nur
# create a list of goldfish names
goldfish = ["Bubbles", "Finley", "Goldie", "Splash", "Nemo"]

# display the list of goldfish
print("Welcome to the Goldfish Playdate Planner!")
print("Our goldfish friends are: " + ", ".join(goldfish))

# ask the user to add a new goldfish name
new_fish = input("Enter the name of a new goldfish: ")
goldfish.append(new_fish)  # add the new name to the list

# show the updated list
print("Updated goldfish list: " + ", ".join(goldfish))

# step 3: ask the user to remove a goldfish by name
fish_to_remove = input("Enter the name of a goldfish to remove: ")

# check if the name is in the list before trying to remove it
if fish_to_remove in goldfish:
    goldfish.remove(fish_to_remove)
    print(fish_to_remove + " has been removed from the list.")
else:
    print("Sorry, " + fish_to_remove + " is not in the list.")

# show the current list after removal
print("Current goldfish list: " + ", ".join(goldfish))

# step 4: shuffle the list and create playdate pairs
import random

print("\nLet's create some playdate pairs!")
random.shuffle(goldfish)  # randomly rearrange the list

# go through the list two at a time to form pairs
for i in range(0, len(goldfish), 2):
    if i + 1 < len(goldfish):
        print(goldfish[i] + " will have a playdate with " + goldfish[i + 1])
    else:
        # if one goldfish is left without a partner
        print(goldfish[i] + " will have a solo play session.")
