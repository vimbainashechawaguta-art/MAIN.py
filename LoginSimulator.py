def login():
    users = {"username": "Traviolla", "Password": "Travkays09"}

    u = input("Username: ")
    p = input("Password: ")

    if u == users["username"] and p == users["Password"]:
        print("Success")
    else:
        print("Fail")

login()