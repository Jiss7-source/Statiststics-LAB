fruits=["mango","apple","banana"]
user=input("enter name of a fruit:").strip()
if user in fruits:
    print(f"{user} is in the list")
else:
    print(f"{user} is not in the list")