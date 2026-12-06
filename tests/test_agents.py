import pytest
import pandas as pd

from datetime import date, timedelta

from src import database

from src.agents import (
    appointment_agent,
    emergency_agent,
    human_support_agent
)

from src.workflow import (
    build_workflow,
    route_intent
)

from src.voice import VOICES


# ISOLATED TEST DATABASE

@pytest.fixture(autouse=True)
def test_database(tmp_path, monkeypatch):

    data_dir = tmp_path / "data"

    data_dir.mkdir()

    tomorrow = (
        date.today() + timedelta(days=1)
    ).isoformat()

    datasets = {

        "doctors": [

            {
                "doctor_id": "D001",
                "doctor_name": "Dr. Arjun",
                "specialization": "General Medicine",
                "consultation_fee": 500,
                "languages": "English, Telugu"
            },

            {
                "doctor_id": "D002",
                "doctor_name": "Dr. Priya",
                "specialization": "Cardiology",
                "consultation_fee": 1000,
                "languages": "English, Hindi"
            }

        ],

        "customers": [

            {
                "customer_id": "C001",
                "customer_name": "Demo Customer",
                "phone": "DEMO-PHONE-001",
                "email": "demo@example.com",
                "preferred_language": "English"
            }

        ],

        "appointments": [

            {
                "appointment_id": "A001",
                "customer_id": "C001",
                "doctor_id": "D001",
                "appointment_date": "2025-01-01",
                "appointment_time": "10:00",
                "status": "Completed"
            }

        ],

        "availability": [

            {
                "slot_id": "S001",
                "doctor_id": "D001",
                "date": tomorrow,
                "time": "10:00",
                "status": "Available"
            },

            {
                "slot_id": "S002",
                "doctor_id": "D002",
                "date": tomorrow,
                "time": "11:00",
                "status": "Available"
            }

        ],

        "faq": [

            {
                "faq_id": "F001",
                "question": "Working hours?",
                "answer": "9 AM to 6 PM"
            }

        ]

    }

    for name, records in datasets.items():

        pd.DataFrame(records).to_csv(
            data_dir / f"{name}.csv",
            index=False
        )

    monkeypatch.setattr(
        database,
        "DATA_DIR",
        data_dir
    )

    monkeypatch.setattr(
        database,
        "DB_PATH",
        data_dir / "test_voicedesk.db"
    )

    database.initialize_database()


# TEST 1: DATABASE INITIALIZATION

def test_database_initialization():

    assert database.DB_PATH.exists()


# TEST 2: DOCTOR RETRIEVAL

def test_get_doctors():

    doctors = database.get_doctors()

    assert len(doctors) == 2


# TEST 3: SPECIALIZATION SEARCH

def test_search_doctor():

    doctors = database.search_doctors(
        "Cardiology"
    )

    assert len(doctors) == 1

    assert doctors.iloc[0]["doctor_id"] == "D002"


# TEST 4: AVAILABLE SLOTS

def test_available_slots():

    slots = database.get_available_slots()

    assert len(slots) == 2


# TEST 5: DOCTOR-SPECIFIC AVAILABILITY

def test_doctor_availability():

    slots = database.get_available_slots(
        "D002"
    )

    assert len(slots) == 1


# TEST 6: CUSTOMER REGISTRATION

def test_customer_registration():

    customer_id = database.register_customer(
        "Test Customer",
        "DEMO-PHONE-999"
    )

    assert customer_id.startswith("C")

    assert database.get_statistics()["customers"] == 2


# TEST 7: DUPLICATE CUSTOMER PREVENTION

def test_duplicate_customer():

    first = database.register_customer(
        "Test Customer",
        "DEMO-PHONE-999"
    )

    second = database.register_customer(
        "Test Customer",
        "DEMO-PHONE-999"
    )

    assert first == second


# TEST 8: APPOINTMENT BOOKING

def test_appointment_booking():

    result = database.book_appointment(
        "C001",
        "S001"
    )

    assert result["success"] is True


# TEST 9: DUPLICATE BOOKING PREVENTION

def test_duplicate_booking():

    first = database.book_appointment(
        "C001",
        "S001"
    )

    second = database.book_appointment(
        "C001",
        "S001"
    )

    assert first["success"] is True

    assert second["success"] is False


# TEST 10: INVALID CUSTOMER

def test_invalid_customer():

    result = database.book_appointment(
        "INVALID",
        "S001"
    )

    assert result["success"] is False


# TEST 11: INVALID SLOT

def test_invalid_slot():

    result = database.book_appointment(
        "C001",
        "INVALID"
    )

    assert result["success"] is False


# TEST 12: BOOKING CONFIRMATION SAFETY

def test_booking_without_confirmation():

    result = appointment_agent(
        customer_name="Test Customer",
        phone="DEMO-PHONE-123",
        slot_id="S001",
        confirmed=False
    )

    assert result["success"] is False

    assert database.get_statistics()["customers"] == 1


# TEST 13: CONFIRMED AGENT BOOKING

def test_confirmed_agent_booking():

    result = appointment_agent(
        customer_name="Test Customer",
        phone="DEMO-PHONE-123",
        slot_id="S001",
        confirmed=True
    )

    assert result["success"] is True


# TEST 14: FAQ RETRIEVAL

def test_faq_retrieval():

    faq = database.get_faq()

    assert not faq.empty


# TEST 15: EMERGENCY RESPONSE

def test_emergency_response():

    response = emergency_agent("English")

    assert "112" in response


# TEST 16: MULTILINGUAL EMERGENCY RESPONSE

def test_multilingual_emergency():

    assert "112" in emergency_agent("Hindi")

    assert "112" in emergency_agent("Telugu")


# TEST 17: HUMAN ESCALATION

def test_human_support():

    response = human_support_agent()

    assert "human" in response.lower()


# TEST 18: WORKFLOW CREATION

def test_workflow_creation():

    workflow = build_workflow()

    assert workflow is not None


# TEST 19: AGENT ROUTING

def test_intent_routing():

    intents = [
        "general",
        "doctor_search",
        "availability",
        "booking",
        "human_support",
        "emergency"
    ]

    for intent in intents:

        result = route_intent({
            "intent": intent
        })

        assert result == intent


# TEST 20: MULTILINGUAL VOICE CONFIGURATION

def test_voice_configuration():

    for language in [
        "English",
        "Hindi",
        "Telugu"
    ]:

        assert language in VOICES

        assert "Male" in VOICES[language]

        assert "Female" in VOICES[language]