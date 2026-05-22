# Database
users_database = []
# Backend Function
def register_user(name):
    users_database.append(name)
    return f"{name} Registered Successfully"
# Frontend Input
user_name = input("Enter Name: ")
# API Call Simulation
response = register_user(user_name)
# Frontend Output
print(response)
# Database Output
print("Database:", users_database)