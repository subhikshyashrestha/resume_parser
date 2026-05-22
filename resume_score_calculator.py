score = 0
python = input("Do you know Python? (yes/no): ")
sql = input("Do you know SQL? (yes/no): ")
if python == "yes":
    score = score + 10
if sql == "yes":
    score = score + 10
print("Resume Score:", score)