users={
    "Deepthi": "7890"
}
def login(username, password):
    if username in users and users[username]==password:
        return "Login Successful"
    else:
        return "Invalid Credentials"
user=input("Enter Username: ")
pwd=input("Enter Password: ")
result=login(user, pwd)
print(result)