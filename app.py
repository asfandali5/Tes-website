Username = input("Enter your Username: ")

if len(Username) > 12:
    print("The username should be less than 12 characters")

if Username.find(" "):
    print("The username should not have spaces")
