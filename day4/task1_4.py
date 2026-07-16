usernames = ["riya", "amansharma", "john", "sarak", "kiranpatel"]
long_names = list(filter(lambda name: len(name) >= 6, usernames))
print("Valid usernames:", long_names)