from bp_auth import login, register
from bp_owner import view_owner, update_owner, delete_owner
from bp_pets import view_pets, create_pet,update_pet, delete_pet
from bp_appointments import view_appointments, create_appointment, reschedule_appointment, complete_appointment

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
        print("--- Pets Menu ---")
        print("1) View Pets")
        print("2) Add Pet")
        print("3) Update Pet")
        print("4) Delete Pet")
        print("5) Back")

        choice = input("Choose: ")

        if choice == "1":
            view_pets(current_user)
        elif choice == "2":
            create_pet(current_user)
        elif choice == "3":
            update_pet(current_user)
        elif choice == "4":
            delete_pet(current_user)
        elif choice == "5":
            return
        else:
            print("Invalid choice.")

def appointments_menu(current_user):
    while True:
        print("--- Appointments Menu ---")
        print("1) View Appointments")
        print("2) Schedule Appointment")
        print("3) Reschedule Appointment")
        print("4) Complete Appointment")
        print("5) Back")

        choice = input("Choose: ")

        if choice == "1":
            view_appointments(current_user)
        elif choice == "2":
            create_appointment(current_user)
        elif choice == "3":
            reschedule_appointment(current_user)
        elif choice == "4":
            complete_appointment(current_user)
        elif choice == "5":
            return
        else:
            print("Invalid choice.")



def main():
    current_user = welcome_menu()

    while current_user:
        print(f"--- Hello, {current_user.name} ---")
        print("1) My Profile")
        print("2) My Pets")
        print("3) My Appointments")
        print("4) Logout")

        choice = input("Choose: ")

        if choice == "1":
            result = owner_menu(current_user)
            if result is None:
                return
        elif choice == "2":
            pets_menu(current_user)
        elif choice == "3":
            appointments_menu(current_user)
        elif choice == "4":
            confirm = input("Are you sure you want to log out? (y/n): ")
            if confirm.lower() == "y":
                print("Logged out.")
                return
        else:
            print("Invalid choice.")

    

main()
    
