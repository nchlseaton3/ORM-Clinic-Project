from models import Owners, Pets, Vets, Appointments, session
from datetime import datetime

date_format = "%Y-%m-%d"


def create_appointment(current_user):
    print("--- Schedule Appointment ---")

    # List pets
    pets = session.query(Pets).filter_by(owner_id=current_user.id).all()
    if not pets:
        print("You must add a pet first.")
        return

    for p in pets:
        print(f"{p.id}. {p.name}")

    pet_id = input("Select Pet ID: ")
    if not pet_id.isdigit():
        print("Invalid Pet ID.")
        return

    pet = session.query(Pets).filter_by(id=int(pet_id), owner_id=current_user.id).first()
    if not pet:
        print("Pet not found.")
        return

    # List vets
    vets = session.query(Vets).all()
    if not vets:
        print("No veterinarians available.")
        return

    for v in vets:
        print(f"{v.id}. Dr. {v.name} ({v.specialization})")

    vet_id = input("Select Vet ID: ")
    if not vet_id.isdigit():
        print("Invalid Vet ID.")
        return

    vet = session.get(Vets, int(vet_id))
    if not vet:
        print("Vet not found.")
        return

    
    date_str = input("Appointment Date (YYYY-MM-DD): ")
    try:
        date_obj = datetime.strptime(date_str, date_format).date()   # just validate format
    except:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    notes = input("Notes: ")

    appt = Appointments(
        pet_id=pet.id,
        veterinarian_id=vet.id,
        appointment_date=date_obj,
        notes=notes,
        status="Scheduled"
    )

    session.add(appt)
    session.commit()
    print("Appointment created.")


def view_appointments(current_user):
    print("--- My Appointments ---")

    pets = session.query(Pets).filter_by(owner_id=current_user.id).all()
    found = False

    for pet in pets:
        for appt in pet.appointments:
            vet_name = appt.vet.name if appt.vet else "Unknown Vet"
            print(f"{appt.id}. {pet.name} with Dr. {vet_name} on {appt.appointment_date} ({appt.status})")
            found = True

    if not found:
        print("No appointments found.")

#Reschedule appointments
#Show appointments with ids (Loop over current user pets, loop over each pets appointments e.g nested loop)
#Select an appointment by id
#ask user for new date
#convert date
#update the appointment date

#Complete appointments
#Show appointments with ids (Loop over current user pets, loop over each pets appointments e.g nested loop)
#query the appointment by id
#change appointment.status to 'complete"
#print success message
