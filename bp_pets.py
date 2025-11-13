from models import Pets, session

def view_pets(current_user):
    print("--- My Pets ---")
    pets = session.query(Pets).filter_by(owner_id=current_user.id).all()

    if not pets:
        print("You have no pets.")
        return

    for p in pets:
        print(f"{p.id}. {p.name} | {p.species} | {p.breed} | {p.age} yrs")


def create_pet(current_user):
    print("--- Add Pet (leave blank to cancel) ---")

    name = input("Name: ")
    if not name:
        print("Cancelled.")
        return

    species = input("Species: ")
    if not species:
        print("Cancelled.")
        return

    breed = input("Breed: ")
    age = input("Age (number): ")
    if not age.isdigit():
        print("Age must be a number.")
        return

    pet = Pets(name=name, species=species, breed=breed, age=int(age), owner_id=current_user.id)
    session.add(pet)
    session.commit()

    print("Pet added.")

def update_pet(current_user):
    print("--- Update Pet ---")
    view_pets(current_user)

    pet_id = input("Enter Pet ID (leave blank to cancel): ")
    if not pet_id:
        print("Cancelled.")
        return

    if not pet_id.isdigit():
        print("Invalid ID.")
        return

    pet = session.query(Pets).filter_by(id=int(pet_id), owner_id=current_user.id).first()
    if not pet:
        print("Pet not found.")
        return

    print("Leave any field blank to keep the current value.")
    new_name = input(f"Name ({pet.name}): ")
    new_species = input(f"Species ({pet.species}): ")
    new_breed = input(f"Breed ({pet.breed}): ")
    new_age = input(f"Age ({pet.age}): ")

    if new_name:
        pet.name = new_name
    if new_species:
        pet.species = new_species
    if new_breed:
        pet.breed = new_breed
    if new_age.isdigit():
        pet.age = int(new_age)

    session.commit()
    print("Pet updated.")

def delete_pet(current_user):
    print("--- Delete Pet ---")
    view_pets(current_user)

    pet_id = input("Enter Pet ID (leave blank to cancel): ")
    if not pet_id:
        print("Cancelled.")
        return

    if not pet_id.isdigit():
        print("Invalid ID.")
        return

    pet = session.query(Pets).filter_by(id=int(pet_id), owner_id=current_user.id).first()
    if not pet:
        print("Pet not found.")
        return

    confirm = input(f"Delete {pet.name}? (y/n): ")
    if confirm == "y":
        session.delete(pet)
        session.commit()
        print("Pet deleted.")
    else:
        print("Cancelled.")





