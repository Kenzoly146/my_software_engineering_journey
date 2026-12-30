
# make a list of three people
invitees = ["Kenny", "Kenzoly", "Stephen"]

print(invitees[0], "you are invited to my birthday party!")
print(invitees[1], "you are invited to my birthday party!")
print(invitees[2], "you are invited to my birthday party!")

print(invitees[0], "Could not make it to the dinner.\nSo I will be inviting IBRAHIM.")

invitees[0] = "Ibrahim"

print(invitees[0], "you are invited to my birthday party!")
print(invitees[1], "you are invited to my birthday party!")
print(invitees[2], "you are invited to my birthday party!")

invitees.insert(0, "Baraka")
invitees.insert(2, "Moses")
invitees.append("Taiwo")

print()

print(invitees[0], "you are invited to my birthday party!")
print(invitees[1], "you are invited to my birthday party!")
print(invitees[2], "you are invited to my birthday party!")
print(invitees[3], "you are invited to my birthday party!")
print(invitees[4], "you are invited to my birthday party!")
print(invitees[5], "you are invited to my birthday party!")

removed_invitee = invitees.pop()
print("Unfortunately,", removed_invitee, "could not make it to the birthday party.")

removed_invitee = invitees.pop()
print("Unfortunately,", removed_invitee, "could not make it to the birthday party.")

removed_invitee = invitees.pop()
print("Unfortunately,", removed_invitee, "could not make it to the birthday party.")

removed_invitee = invitees.pop()
print("Unfortunately,", removed_invitee, "could not make it to the birthday party.")

print(invitees)

del invitees[0]
del invitees[0]

print(invitees)
