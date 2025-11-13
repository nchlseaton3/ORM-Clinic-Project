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

#Update pets function
#display current users pets
#allow them to select a pet BY NAME
#query that pet from the database
#get updated info from the user
#set that pets info to the new info
#commit changes
#print new pet info


#Delete pets function
#display current users pets
#allow them to select a pet BY NAME
#query that pet from the database
#Ask user if they are sure they want to delete this pet
#delete pet from the session
#commit changes




