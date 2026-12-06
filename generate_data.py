import pandas as pd
from pathlib import Path
from datetime import date, timedelta

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)

today = date.today()

# 1. DOCTORS DATASET

doctors = [
    ["D001", "Dr. Arjun", "General Medicine", 500, "English, Telugu"],
    ["D002", "Dr. Priya", "Cardiology", 1000, "English, Hindi"],
    ["D003", "Dr. Rahul", "Dermatology", 700, "English, Telugu"],
    ["D004", "Dr. Sneha", "Pediatrics", 600, "English, Hindi"],
    ["D005", "Dr. Vikram", "Orthopedics", 900, "English, Telugu"],
    ["D006", "Dr. Anjali", "Neurology", 1200, "English, Hindi"],
    ["D007", "Dr. Kiran", "Dentistry", 500, "English, Telugu"],
    ["D008", "Dr. Meera", "Ophthalmology", 700, "English, Hindi"],
    ["D009", "Dr. Ravi", "ENT", 600, "English, Telugu"],
    ["D010", "Dr. Kavya", "General Medicine", 500, "English, Hindi, Telugu"]
]

pd.DataFrame(
    doctors,
    columns=[
        "doctor_id",
        "doctor_name",
        "specialization",
        "consultation_fee",
        "languages"
    ]
).to_csv(DATA_DIR / "doctors.csv", index=False)


# 2. CUSTOMERS DATASET

customers = []

languages = ["English", "Telugu", "Hindi"]

for i in range(1, 21):

    customers.append([
        f"C{i:03}",
        f"Demo Customer {i}",
        f"DEMO-PHONE-{i:03}",
        f"customer{i}@example.com",
        languages[(i - 1) % 3]
    ])

pd.DataFrame(
    customers,
    columns=[
        "customer_id",
        "customer_name",
        "phone",
        "email",
        "preferred_language"
    ]
).to_csv(DATA_DIR / "customers.csv", index=False)


# 3. APPOINTMENTS DATASET

appointments = []

statuses = ["Completed", "Cancelled"]

for i in range(1, 21):

    appointments.append([
        f"A{i:03}",
        f"C{i:03}",
        f"D{((i - 1) % 10) + 1:03}",
        str(today - timedelta(days=i)),
        "10:00",
        statuses[(i - 1) % 2]
    ])

pd.DataFrame(
    appointments,
    columns=[
        "appointment_id",
        "customer_id",
        "doctor_id",
        "appointment_date",
        "appointment_time",
        "status"
    ]
).to_csv(DATA_DIR / "appointments.csv", index=False)


# 4. FREQUENTLY ASKED QUESTIONS

faq = [
    ["F001", "What are your working hours?",
     "The hospital is open from 9 AM to 6 PM."],

    ["F002", "Where is the hospital located?",
     "CarePlus is a fictional hospital used for this demonstration."],

    ["F003", "How can I book an appointment?",
     "Provide your name, preferred doctor, date and time."],

    ["F004", "Can I cancel my appointment?",
     "Cancellation requests can be forwarded to reception."],

    ["F005", "Can I reschedule my appointment?",
     "Rescheduling requests can be forwarded to reception."],

    ["F006", "Do you have a cardiologist?",
     "Yes, Dr. Priya specializes in cardiology."],

    ["F007", "Do you have a dermatologist?",
     "Yes, Dr. Rahul specializes in dermatology."],

    ["F008", "Do you have a pediatrician?",
     "Yes, Dr. Sneha specializes in pediatrics."],

    ["F009", "Do you have a neurologist?",
     "Yes, Dr. Anjali specializes in neurology."],

    ["F010", "Do you provide dental services?",
     "Yes, Dr. Kiran provides dental consultations."],

    ["F011", "Do you provide eye consultations?",
     "Yes, Dr. Meera specializes in ophthalmology."],

    ["F012", "Do you have an ENT specialist?",
     "Yes, Dr. Ravi specializes in ENT."],

    ["F013", "What is the general consultation fee?",
     "General medicine consultation costs INR 500."],

    ["F014", "What is the cardiology consultation fee?",
     "Cardiology consultation costs INR 1000."],

    ["F015", "What is the dermatology consultation fee?",
     "Dermatology consultation costs INR 700."],

    ["F016", "Do you accept insurance?",
     "Please contact reception for insurance verification."],

    ["F017", "What payment methods are accepted?",
     "The demo hospital accepts cash, cards and UPI."],

    ["F018", "Do you provide emergency services?",
     "This demo receptionist does not handle emergencies. Contact emergency services."],

    ["F019", "Can I speak to a human?",
     "Your request can be flagged for human assistance."],

    ["F020", "Do you support Telugu?",
     "Yes, the receptionist supports Telugu."],

    ["F021", "Do you support Hindi?",
     "Yes, the receptionist supports Hindi."],

    ["F022", "Do you support English?",
     "Yes, the receptionist supports English."],

    ["F023", "What documents should I bring?",
     "Please bring identification and relevant previous medical records."],

    ["F024", "How early should I arrive?",
     "Please arrive 15 minutes before your appointment."],

    ["F025", "Can the AI recommend medicines?",
     "No. Please consult a qualified medical professional."]
]

pd.DataFrame(
    faq,
    columns=[
        "faq_id",
        "question",
        "answer"
    ]
).to_csv(DATA_DIR / "faq.csv", index=False)


# 5. DOCTOR AVAILABILITY DATASET

availability = []

times = ["10:00", "11:00", "15:00"]

for i in range(1, 11):

    for j, appointment_time in enumerate(times):

        availability.append([
            f"S{len(availability) + 1:03}",
            f"D{i:03}",
            str(today + timedelta(days=j + 1)),
            appointment_time,
            "Available"
        ])

pd.DataFrame(
    availability,
    columns=[
        "slot_id",
        "doctor_id",
        "date",
        "time",
        "status"
    ]
).to_csv(DATA_DIR / "availability.csv", index=False)


# VERIFY ALL DATASETS

print("\nVoiceDesk AI - Dataset Generation Successful!\n")

total = 0

for filename in [
    "doctors.csv",
    "customers.csv",
    "appointments.csv",
    "faq.csv",
    "availability.csv"
]:

    df = pd.read_csv(DATA_DIR / filename)

    print(f"{filename}: {len(df)} records")

    total += len(df)

print(f"\nTotal Records: {total}")
print("\nAll datasets generated successfully!")