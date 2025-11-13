from models import session

def view_owner(current_user):
    print("--- My Profile ---")
    print(f"Name : {current_user.name}")
    print(f"Phone: {current_user.phone}")
    print(f"Email: {current_user.email}")


def update_owner(current_user):
    print("--- Update Profile (leave blank to keep current) ---")

    new_name = input(f"Name ({current_user.name}): ")
    new_phone = input(f"Phone ({current_user.phone}): ")
    new_email = input(f"Email ({current_user.email}): ")
    new_password = input("New Password (leave blank to keep current): ")

    if new_name:
        current_user.name = new_name
    if new_phone:
        current_user.phone = new_phone
    if new_email:
        current_user.email = new_email
    if new_password:
        current_user.password = new_password

    session.commit()
    print("Profile updated.")


def delete_owner(current_user):
    confirm = input("Are you sure you want to delete your account? (y/n): ").lower()

    if confirm == "y":
        try:
            session.delete(current_user)
            session.commit()
            print("Account deleted.")
            return None
        except:
            session.rollback()
            print("Unable to delete account. You may have pets or appointments still linked.")
            return current_user

    print("Deletion cancelled.")
    return current_user
