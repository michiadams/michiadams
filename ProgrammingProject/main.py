import json
import sys
import os

patients = {}
appointments = []

# Load saved information
def load_data(filename):
    global patients, appointments

    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                data = json.load(file)

                patients = data.get("patients", {})
                appointments = data.get("appointments", [])

            print("Welcome back! Your saved data has been loaded.")

        except (json.JSONDecodeError, OSError):
            print("Sorry, we could not load your saved data.")
            print("The system will start with empty records.")
    else:
        print("Welcome! No previous records were found.")


# Check that an input is not empty
def get_input(message):
    while True:
        answer = input(message).strip()

        if answer == "":
            print("Sorry, this field cannot be left empty. Please try again.")
        else:
            return answer


# Add a new patient
def add_patient():
    print("\n--- Add New Patient ---")

    patient_id = get_input("Enter patient ID: ")

    if patient_id in patients:
        print("Sorry, this patient ID is already registered.")
        return

    name = get_input("Enter patient name: ")

    contact = get_input("Enter contact number: ")

    if not contact.isdigit():
        print("Sorry, the contact number should contain digits only.")
        return

    birth_date = get_input("Enter date of birth (DD/MM/YYYY): ")

    patients[patient_id] = {
        "name": name,
        "contact": contact,
        "birth_date": birth_date
    }

    print("Thank you! The patient has been registered successfully.")


# Remove a patient
def remove_patient():
    print("\n--- Remove Patient ---")

    patient_id = get_input("Enter patient ID: ")

    if patient_id in patients:
        del patients[patient_id]

        print("The patient has been removed successfully.")
    else:
        print("Sorry, we could not find a patient with that ID.")


# Search for a patient
def search_patient():
    print("\n--- Search Patient ---")

    patient_id = get_input("Enter patient ID: ")

    if patient_id in patients:
        print("\nPatient details:")
        print("ID:", patient_id)
        print("Name:", patients[patient_id]["name"])
        print("Contact:", patients[patient_id]["contact"])
        print("Date of birth:", patients[patient_id]["birth_date"])
    else:
        print("Sorry, no patient was found with that ID.")


# Book an appointment
def book_appointment():
    print("\n--- Book Appointment ---")

    patient_id = get_input("Enter patient ID: ")

    if patient_id not in patients:
        print("Sorry, that patient is not registered.")
        print("Please register the patient before booking.")
        return

    date = get_input("Enter appointment date (DD/MM/YYYY): ")
    time = get_input("Enter appointment time (HH:MM): ")

    # Check the date format
    try:
        day, month, year = date.split("/")

        if len(day) != 2 or len(month) != 2 or len(year) != 4:
            print("Sorry, please enter the date as DD/MM/YYYY.")
            return

        day = int(day)
        month = int(month)
        year = int(year)

        if month < 1 or month > 12 or day < 1 or day > 31:
            print("Sorry, please enter a valid date.")
            return

    except ValueError:
        print("Sorry, the date format is incorrect. Please use DD/MM/YYYY.")
        return

    # Check the time format
    try:
        hour, minute = time.split(":")

        if len(hour) != 2 or len(minute) != 2:
            print("Sorry, please enter the time as HH:MM.")
            return

        hour = int(hour)
        minute = int(minute)

        if hour < 0 or hour > 23 or minute < 0 or minute > 59:
            print("Sorry, please enter a valid time.")
            return

    except ValueError:
        print("Sorry, the time format is incorrect. Please use HH:MM.")
        return

    slot = date + " " + time

    # Check whether the appointment is already booked
    for appointment in appointments:
        if appointment["slot"] == slot:
            print("Sorry, this appointment slot is already booked.")
            return

    appointments.append({
        "patient_id": patient_id,
        "slot": slot
    })

    print("Thank you! Your appointment has been booked successfully.")


# View available appointment slots
def view_slots():
    print("\n--- Available Appointment Slots ---")

    date = get_input("Enter date (DD/MM/YYYY): ")

    available_slots = [
        "09:00", "10:00", "11:00",
        "13:00", "14:00", "15:00"
    ]

    print("\nAvailable appointments:")

    found_slot = False

    for time in available_slots:
        slot = date + " " + time
        booked = False

        for appointment in appointments:
            if appointment["slot"] == slot:
                booked = True

        if not booked:
            print(time)
            found_slot = True

    if not found_slot:
        print("Sorry, there are no available appointments on this date.")


# Display all patients
def display_patients():
    print("\n--- Registered Patients ---")

    if len(patients) == 0:
        print("There are currently no registered patients.")
    else:
        for patient_id in patients:
            print("\nPatient ID:", patient_id)
            print("Name:", patients[patient_id]["name"])
            print("Contact:", patients[patient_id]["contact"])
            print("Date of birth:", patients[patient_id]["birth_date"])


# Save information
def save_data(filename):
    data = {
        "patients": patients,
        "appointments": appointments
    }

    try:
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        print("Your information has been saved successfully.")

    except OSError:
        print("Sorry, there was a problem saving your information.")


# Main menu
def main():
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = "hospital_data.json"

    load_data(filename)

    while True:
        print("\n===== GP BOOKING SYSTEM =====")
        print("1. Add patient")
        print("2. Remove patient")
        print("3. Search patient")
        print("4. Book appointment")
        print("5. View available slots")
        print("6. Display all patients")
        print("7. Exit")

        choice = input("\nPlease choose an option (1-7): ").strip()

        if choice == "1":
            add_patient()

        elif choice == "2":
            remove_patient()

        elif choice == "3":
            search_patient()

        elif choice == "4":
            book_appointment()

        elif choice == "5":
            view_slots()

        elif choice == "6":
            display_patients()

        elif choice == "7":
            save_data(filename)
            print("Thank you for using the GP Booking System. Goodbye!")
            break

        else:
            print("Sorry, that is not a valid option. Please choose between 1 and 7.")


# Start the program
main()