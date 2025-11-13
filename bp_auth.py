from models import Owners, session #Need the Users model to create and search for users
#need the sesssion to add users to our db


def login():
    print("--- Login ---")

    email = input("Email (leave blank to go back): ")
    if not email:
        print("Returning to main menu.")
        return None

    owner = session.query(Owners).filter_by(email=email).first()
    if not owner:
        print("No account found with that email.")
        return None

    password = input("Password: ")
    if owner.password != password:
        print("Incorrect password.")
        return None

    print("Login successful.")
    return owner


def register():
    print("--- Register ---")

    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    password = input("Password: ")

    if not name or not phone or not email or not password:
        print("Registration cancelled. All fields are required.")
        return None

    existing = session.query(Owners).filter_by(email=email).first()
    if existing:
        print("An account with that email already exists.")
        return None

    owner = Owners(name=name, phone=phone, email=email, password=password)
    session.add(owner)
    session.commit()

    print("Registration successful.")
    return owner




