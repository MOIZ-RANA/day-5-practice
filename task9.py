# Given a list of names ["ali", "ahmed", "usman"], create a new list where each name starts with a capital letter.
names=["ali", "ahmed", "usman"]
name = "asfar"

print(name.capitalize())

new = [x.capitalize() for x in names ]
print(new)