from bp_auth import login, register
from bp_owner import view_owner, update_owner, delete_owner


def welcome_menu():
    while True:
        print("--- Welcome to Pet Clinic ---")
        print("1) Login")
        print("2) Register")
        print("3) Exit")

        choice = input("Choose: ")

        if choice == "1":
            user = login()
            if user:
                return user
        elif choice == "2":
            user = register()
            if user:
                return user
        elif choice == "3":
            confirm = input("Are you sure you want to exit? (y/n): ")
            if confirm.lower() == "y":
                print("Goodbye.")
                return None
        else:
            print("Invalid choice. Try again.")

def owner_menu(current_user):
    while True:
        print("--- Owner Menu ---")
        print("1) View Profile")
        print("2) Update Profile")
        print("3) Delete Profile")
        print("4) Back")

        choice = input("Choose: ")

        if choice == "1":
            view_owner(current_user)
        elif choice == "2":
            update_owner(current_user)
        elif choice == "3":
            result = delete_owner(current_user)
            if result is None:
                return None
        elif choice == "4":
            return current_user
        else:
            print("Invalid selection.")

def pets_menu(current_user):
    while True:
        print("""
1.) View my Pets
2.) Create Pet
3.) Update Pet
4.) Delete Pet
5.) Back""")
        choice = input("choose 1-5: ")
        if choice == '1':
            #function that displays the current user's pets
            pass
        elif choice == '2':
            #function to create a new pet linked to the current user, add to db
            pass
        elif choice == '3':
            #function to update a particular pet 
            pass
        elif choice == '4':
            #function to delete a particuler pet
            pass
        elif choice == '5':
            return
        else:
            print("Invalid Selection.")

def appointments_menu(current_user):
    while True:
        print("""
1.) schedule appointment
2.) view appointments
3.) reschdule appointment
4.) Complete appointment
5.) Back
""")
        choice = input("choose 1-5: ")
        if choice == '1':
            #Function to create a new appointment between one of the user's pets
            #and one of the vets
            pass
        elif choice == '2':
            #View current user's appointments
            pass
        elif choice == '3':
            #Reschedule appointment (change the date)
            pass
        elif choice == '4':
            #Complete appointment (change status to complete)
            pass
        elif choice =='5':
            return


def main():
    
    current_user = welcome_menu() 

    #After you test you login and register functions, it might be more efficient
    #to set current_user to a user in your db so you don't have to log in everytime
    #you want to test something.
    
    if current_user:
        while True:
            print("""
        --------- Pet Clinic --------
        1.) Manage Profile
        2.) My Pets
        3.) My Appointments
        """)
            choice = input("choose 1-3: ")
            if choice == '1':
                owner_menu(current_user)
            elif choice == '2':
                pets_menu(current_user)
            elif choice == '3':
                appointments_menu(current_user)
            else:
                print("Invalid Selection.")
    

main()
    
