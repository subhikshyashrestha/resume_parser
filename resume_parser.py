score = 0
python = input("Do you know Python? (yes/no): ")
django = input("Do you know Django? (yes/no): ")
react = input("Do you know React? (yes/no): ")
if python == "yes":
    score = score + 10
if django == "yes":
    score = score + 10
if react == "yes":
    score = score + 10
print("Resume Parser Score:", score)