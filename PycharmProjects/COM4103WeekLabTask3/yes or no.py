userInput = input("are you sure you want to delete the record?(y/n)").lower()
if userInput == "y":
    print("deleting record")
elif userInput == "n":
    print("not deleting record")
else:
    print("invalid input ")