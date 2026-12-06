import streamlit as st
import pandas as pd
import tempfile
import hashlib

from pathlib import Path
from datetime import datetime
from html import escape

from src.database import (
    initialize_database,
    get_statistics,
    get_doctors,
    get_available_slots,
    get_appointments
)

from src.workflow import run_receptionist
from src.agents import appointment_agent
from src.speech import transcribe_audio
from src.voice import text_to_speech


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="VoiceDesk AI | Intelligent Reception",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# PREMIUM UI DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>

:root {
    --primary: #10B981;
    --gold: #D4AF37;
    --mint: #6EE7B7;
    --background: #071410;
    --surface: #102820;
    --border: #245044;
    --text: #F1F5F9;
    --muted: #94B8A8;
}

.stApp {
    background:
        radial-gradient(
            ellipse at top right,
            #103D2E 0%,
            transparent 40%
        ),
        #071410;
    color: var(--text);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1600px;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0B211B,
        #071410
    );
    border-right: 1px solid #245044;
}

[data-testid="stSidebar"] .stRadio label {
    padding: 7px 4px;
}

h1, h2, h3 {
    letter-spacing: -0.6px;
}

.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        110deg,
        #047857,
        #10B981
    );
    color: white;
    border: 1px solid #34D399;
    border-radius: 12px;
    min-height: 44px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #059669;
    color: white;
    border-color: #D4AF37;
    box-shadow: 0 5px 20px #10B98122;
}

[data-testid="stMetric"] {
    background: #102820;
    border: 1px solid #245044;
    padding: 20px;
    border-radius: 16px;
}

[data-testid="stMetricValue"] {
    color: #6EE7B7;
}

[data-testid="stChatMessage"] {
    background: #102820;
    border: 1px solid #245044;
    border-radius: 15px;
    padding: 14px;
    margin-bottom: 12px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #245044;
    border-radius: 16px;
}

[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

.brand {
    padding: 8px 0 25px 0;
}

.brand-icon {
    display: inline-block;
    background: linear-gradient(
        135deg,
        #059669,
        #34D399
    );
    padding: 12px 16px;
    border-radius: 14px;
    font-size: 25px;
}

.brand-title {
    color: white;
    font-size: 28px;
    font-weight: 800;
    margin-top: 12px;
}

.brand-subtitle {
    color: #94B8A8;
    font-size: 12px;
    letter-spacing: 2px;
}

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(
        120deg,
        #123D30 0%,
        #0C2A21 65%,
        #20452A 100%
    );
    border: 1px solid #356C55;
    border-radius: 24px;
    padding: 36px;
    margin-bottom: 25px;
}

.hero-label {
    color: #D4AF37;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: #F8FAFC;
    margin: 12px 0;
}

.hero p {
    color: #A7CDBB;
    font-size: 16px;
    max-width: 700px;
    line-height: 1.7;
}

.hero-orb {
    position: absolute;
    top: 30px;
    right: 45px;
    width: 145px;
    height: 145px;
    border-radius: 50%;
    background: radial-gradient(
        circle,
        #6EE7B7,
        #10B98155,
        transparent 70%
    );
    opacity: 0.55;
    pointer-events: none;
}

.status-badge {
    display: inline-block;
    background: #10B98118;
    color: #6EE7B7;
    border: 1px solid #10B98155;
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 600;
}

.metric-card {
    background: linear-gradient(
        145deg,
        #132F25,
        #0D211A
    );
    border: 1px solid #245044;
    border-radius: 18px;
    padding: 22px;
    min-height: 160px;
    margin-bottom: 12px;
}

.metric-icon {
    font-size: 23px;
    margin-bottom: 12px;
}

.metric-label {
    color: #94B8A8;
    font-size: 13px;
}

.metric-value {
    font-size: 36px;
    font-weight: 800;
    color: #F8FAFC;
    margin: 5px 0;
}

.metric-note {
    color: #6EE7B7;
    font-size: 11px;
}

.feature-card {
    background: #102820;
    border: 1px solid #245044;
    border-radius: 18px;
    padding: 24px;
    min-height: 180px;
    margin-bottom: 15px;
}

.feature-card:hover {
    border-color: #10B981;
}

.feature-icon {
    font-size: 28px;
}

.feature-title {
    color: #F8FAFC;
    font-size: 18px;
    font-weight: 700;
    margin: 14px 0 8px;
}

.feature-description {
    color: #94B8A8;
    font-size: 13px;
    line-height: 1.6;
}

.gold-label {
    color: #D4AF37;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
}

.doctor-card {
    background: linear-gradient(
        145deg,
        #16372A,
        #102820
    );
    border: 1px solid #245044;
    border-radius: 20px;
    padding: 25px;
    margin-bottom: 16px;
    min-height: 235px;
}

.doctor-avatar {
    width: 58px;
    height: 58px;
    background: #10B98122;
    border: 1px solid #10B98166;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    color: #6EE7B7;
    font-size: 24px;
    font-weight: 700;
}

.doctor-name {
    color: white;
    font-size: 20px;
    font-weight: 700;
    margin-top: 15px;
}

.doctor-specialty {
    color: #6EE7B7;
    font-size: 13px;
    margin: 7px 0;
}

.doctor-fee {
    color: #D4AF37;
    font-size: 24px;
    font-weight: 700;
    margin: 12px 0;
}

.developer-card {
    background: #102820;
    border: 1px solid #245044;
    border-radius: 16px;
    padding: 18px;
    margin-top: 15px;
}

.footer {
    color: #759D8B;
    font-size: 12px;
    text-align: center;
    padding: 15px;
}

@media (max-width: 768px) {
    .hero {
        padding: 24px;
    }

    .hero h1 {
        font-size: 29px;
    }

    .hero-orb {
        display: none;
    }

    .metric-card {
        min-height: 140px;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# DATABASE
# =====================================================

initialize_database()


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "messages": [],
    "last_audio": None,
    "last_result": {},
    "last_recording": None,
    "booking_success": None,
    "recording_key": 0
}

for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value


# =====================================================
# REUSABLE UI COMPONENTS
# =====================================================

def metric_card(icon, label, value, note):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def feature_card(icon, title, description):

    st.markdown(
        f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-description">
                {description}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_label(text):

    st.markdown(
        f'<div class="gold-label">{text}</div>',
        unsafe_allow_html=True
    )


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">🎙️</div>
        <div class="brand-title">VoiceDesk AI</div>
        <div class="brand-subtitle">
            INTELLIGENT RECEPTION
        </div>
    </div>
    """, unsafe_allow_html=True)

    section_label("WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "◈ Command Center",
            "🎙 AI Receptionist",
            "📅 Appointments",
            "✚ Doctor Directory",
            "▥ Business Analytics",
            "⬡ AI Architecture",
            "◎ Developer Profile"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    section_label("VOICE PREFERENCES")

    language = st.selectbox(
        "Conversation Language",
        ["English", "Hindi", "Telugu"]
    )

    gender = st.selectbox(
        "Voice Personality",
        ["Female", "Male"]
    )

    enable_voice = st.toggle(
        "Spoken Responses",
        value=True
    )

    st.divider()

    st.markdown(
        '<span class="status-badge">'
        '● Database Ready'
        '</span>',
        unsafe_allow_html=True
    )

    st.caption("Local AI workspace · Demo data")

    st.markdown("""
    <div class="developer-card">
        <div style="color:#D4AF37;font-size:11px;">
            DESIGNED & DEVELOPED BY
        </div>
        <div style="font-size:18px;font-weight:700;
                    margin-top:8px;">
            Sai Reddy
        </div>
        <div style="font-size:12px;color:#94B8A8;
                    margin-top:5px;">
            Agentic AI & Automation Engineer
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# GLOBAL HEADER
# =====================================================

current_date = datetime.now().strftime(
    "%A, %d %B %Y"
)

st.caption(
    f"CA​​REPLUS HEALTH CENTER  /  {current_date}"
)

st.caption(
    "Fictional healthcare demonstration. "
    "Use synthetic data only. Not an emergency service."
)


# =====================================================
# PAGE 1 — COMMAND CENTER
# =====================================================

if page == "◈ Command Center":

    st.markdown("""
    <div class="hero">
        <div class="hero-orb"></div>
        <div class="hero-label">
            INTELLIGENT HEALTHCARE WORKSPACE
        </div>
        <h1>Welcome to VoiceDesk AI.</h1>
        <p>
            An intelligent digital reception experience
            powered by autonomous agents, multilingual
            communication and smart appointment workflows.
        </p>
        <span class="status-badge">
            ● Reception workspace ready
        </span>
    </div>
    """, unsafe_allow_html=True)

    section_label("OPERATIONAL OVERVIEW")

    st.subheader("Your reception at a glance")

    stats = get_statistics()

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        metric_card(
            "✚",
            "Medical Specialists",
            stats["doctors"],
            "Doctor directory"
        )

    with c2:
        metric_card(
            "👥",
            "Registered Customers",
            stats["customers"],
            "Customer database"
        )

    with c3:
        metric_card(
            "📋",
            "Appointments",
            stats["appointments"],
            "Total records"
        )

    with c4:
        metric_card(
            "◷",
            "Available Slots",
            stats["available_slots"],
            "Ready for booking"
        )

    with c5:
        metric_card(
            "✓",
            "Confirmed Bookings",
            stats["confirmed_appointments"],
            "Successfully reserved"
        )

    st.divider()

    section_label("AI CAPABILITIES")

    st.subheader("Intelligence built into every interaction")

    c1, c2, c3 = st.columns(3)

    with c1:

        feature_card(
            "🎙️",
            "Voice Intelligence",
            "Understand customer speech using "
            "local multilingual speech recognition."
        )

        feature_card(
            "📅",
            "Smart Scheduling",
            "Discover available slots and confirm "
            "appointments with duplicate prevention."
        )

    with c2:

        feature_card(
            "🧠",
            "Agentic Intelligence",
            "Specialized AI agents collaborate "
            "through conditional workflow routing."
        )

        feature_card(
            "🌐",
            "Multilingual Communication",
            "Interact naturally in English, "
            "Hindi and Telugu."
        )

    with c3:

        feature_card(
            "🔊",
            "Personalized Voices",
            "Choose male or female voice responses "
            "for a personalized experience."
        )

        feature_card(
            "📊",
            "Operational Intelligence",
            "Explore appointment trends, "
            "booking performance and business insights."
        )

    st.divider()

    section_label("RECENT ACTIVITY")

    st.subheader("Latest appointments")

    st.dataframe(
        get_appointments().head(8),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# PAGE 2 — AI RECEPTIONIST
# =====================================================

elif page == "🎙 AI Receptionist":

    st.title("AI Receptionist")

    st.caption(
        "Your multilingual intelligent conversation workspace."
    )

    chat_area, control_area = st.columns([3, 1])

    with control_area:

        with st.container(border=True):

            section_label("SESSION CONTROLS")

            st.subheader("Conversation")

            st.metric(
                "Messages",
                len(st.session_state.messages)
            )

            st.write("Language:", language)

            st.write("Voice:", gender)

            result = st.session_state.last_result

            st.write(
                "Last intent:",
                result.get("intent", "Waiting")
            )

            if result.get("human_required"):

                st.warning(
                    "Human assistance recommended. "
                    "No automatic transfer has occurred."
                )

            if result.get("booking_required"):

                st.info(
                    "Open Appointments to select "
                    "and confirm a booking."
                )

            if st.button(
                "Clear Conversation",
                use_container_width=True
            ):

                st.session_state.messages = []
                st.session_state.last_audio = None
                st.session_state.last_result = {}
                st.session_state.last_recording = None
                st.session_state.recording_key += 1

                st.rerun()

        with st.container(border=True):

            section_label("SUGGESTED QUESTIONS")

            st.caption("Try these sample requests:")

            suggestions = [
                "Who is your cardiologist?",
                "What are your working hours?",
                "Show available appointments.",
                "What is the consultation fee?"
            ]

            for suggestion in suggestions:

                st.write("→", suggestion)

    with chat_area:

        if not st.session_state.messages:

            st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">🎙️</div>
                <div class="feature-title">
                    Hello! How can I help you today?
                </div>
                <div class="feature-description">
                    Ask about doctors, consultation fees,
                    hospital services or available appointments.
                    Speak naturally or type your message.
                </div>
            </div>
            """, unsafe_allow_html=True)

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.write(message["content"])

        voice_tab, text_tab = st.tabs([
            "🎙 Voice Conversation",
            "⌨ Text Conversation"
        ])

        voice_message = None
        text_message = None

        with voice_tab:

            recording = st.audio_input(
                "Record your voice",
                key=f"voice_input_{st.session_state.recording_key}"
            )

            if recording is not None:

                if st.button(
                    "Process Voice Message",
                    use_container_width=True
                ):

                    audio_bytes = recording.getvalue()

                    recording_hash = hashlib.sha256(
                        audio_bytes
                    ).hexdigest()

                    if recording_hash == st.session_state.last_recording:

                        st.info(
                            "This recording was already processed. "
                            "Record a new message."
                        )

                    else:

                        temp_path = None

                        try:

                            with st.spinner(
                                "Listening to your message..."
                            ):

                                with tempfile.NamedTemporaryFile(
                                    suffix=".wav",
                                    delete=False
                                ) as temp:

                                    temp.write(audio_bytes)

                                    temp_path = temp.name

                                transcription = transcribe_audio(
                                    temp_path
                                )

                                voice_message = transcription["text"]

                                if voice_message.strip():

                                    st.success(
                                        f"Recognized: {voice_message}"
                                    )

                                    st.session_state.last_recording = (
                                        recording_hash
                                    )

                                else:

                                    st.warning(
                                        "No speech detected. "
                                        "Please try again."
                                    )

                        except Exception as error:

                            st.error(
                                f"Voice recognition failed: {error}"
                            )

                        finally:

                            if temp_path:

                                Path(temp_path).unlink(
                                    missing_ok=True
                                )

        with text_tab:

            with st.form(
                "message_form",
                clear_on_submit=True
            ):

                typed_message = st.text_input(
                    "Your message",
                    placeholder="Ask VoiceDesk AI..."
                )

                submitted = st.form_submit_button(
                    "Send Message",
                    use_container_width=True
                )

                if submitted:

                    text_message = typed_message

        user_message = voice_message or text_message

        if user_message and user_message.strip():

            previous_history = list(
                st.session_state.messages
            )

            st.session_state.last_audio = None

            st.session_state.last_result = {}

            st.session_state.messages.append({
                "role": "user",
                "content": user_message
            })

            with st.chat_message("user"):

                st.write(user_message)

            with st.chat_message("assistant"):

                try:

                    with st.status(
                        "VoiceDesk AI is processing...",
                        expanded=True
                    ) as status:

                        st.write("Analyzing customer intent")

                        result = run_receptionist(
                            message=user_message,
                            history=previous_history,
                            language=language
                        )

                        response = result["response"]

                        st.write(
                            "Detected intent:",
                            result["intent"]
                        )

                        st.session_state.last_result = result

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": response
                        })

                        status.update(
                            label="AI response ready",
                            state="complete",
                            expanded=False
                        )

                    st.write(response)

                    if enable_voice:

                        audio_path = None

                        try:

                            with st.spinner(
                                "Generating natural voice..."
                            ):

                                audio_path = text_to_speech(
                                    response,
                                    language,
                                    gender
                                )

                                st.session_state.last_audio = (
                                    Path(audio_path).read_bytes()
                                )

                        except Exception:

                            st.warning(
                                "Voice service unavailable. "
                                "Text response remains available."
                            )

                        finally:

                            if audio_path:

                                Path(audio_path).unlink(
                                    missing_ok=True
                                )

                    st.rerun()

                except Exception as error:

                    st.error(
                        "AI connection failed. Check your "
                        "Azure endpoint and deployment."
                    )

                    with st.expander("Technical details"):

                        st.write(
                            type(error).__name__
                        )

        if (
            enable_voice
            and st.session_state.last_audio
        ):

            st.caption("Latest voice response")

            st.audio(
                st.session_state.last_audio,
                format="audio/mp3"
            )


# =====================================================
# PAGE 3 — APPOINTMENT MANAGEMENT
# =====================================================

elif page == "📅 Appointments":

    st.title("Appointment Management")

    st.caption(
        "Manage doctor schedules and confirm customer bookings."
    )

    stats = get_statistics()

    c1, c2, c3 = st.columns(3)

    with c1:

        metric_card(
            "📋",
            "All Appointments",
            stats["appointments"],
            "Total appointment records"
        )

    with c2:

        metric_card(
            "◷",
            "Available Slots",
            stats["available_slots"],
            "Open scheduling slots"
        )

    with c3:

        metric_card(
            "✓",
            "Confirmed",
            stats["confirmed_appointments"],
            "Reserved appointments"
        )

    booking_tab, records_tab = st.tabs([
        "New Appointment",
        "Appointment Records"
    ])

    with booking_tab:

        if st.session_state.booking_success:

            result = st.session_state.booking_success

            st.success(
                f"Appointment confirmed! "
                f"Booking ID: {result['appointment_id']} | "
                f"{result['date']} at {result['time']}"
            )

            if st.button("Dismiss Confirmation"):

                st.session_state.booking_success = None

                st.rerun()

        doctors = get_doctors()

        doctor_options = {
            row["doctor_id"]:
            f'{row["doctor_name"]} — '
            f'{row["specialization"]}'
            for _, row in doctors.iterrows()
        }

        left, right = st.columns([2, 1])

        with left:

            with st.container(border=True):

                section_label("BOOK AN APPOINTMENT")

                doctor_id = st.selectbox(
                    "Select Medical Specialist",
                    list(doctor_options.keys()),
                    format_func=lambda x: doctor_options[x]
                )

                slots = get_available_slots(doctor_id)

                if slots.empty:

                    st.warning(
                        "No appointments available "
                        "for this doctor."
                    )

                else:

                    slot_options = {
                        row["slot_id"]:
                        f'{row["date"]} at {row["time"]}'
                        for _, row in slots.iterrows()
                    }

                    with st.form("appointment_form"):

                        name = st.text_input(
                            "Customer Name",
                            placeholder="Demo Customer"
                        )

                        phone = st.text_input(
                            "Demo Phone Number",
                            placeholder="DEMO-PHONE-101"
                        )

                        slot_id = st.selectbox(
                            "Available Appointment",
                            list(slot_options.keys()),
                            format_func=lambda x: slot_options[x]
                        )

                        confirmed = st.checkbox(
                            "I confirm this appointment."
                        )

                        submitted = st.form_submit_button(
                            "Confirm Appointment",
                            use_container_width=True
                        )

                        if submitted:

                            try:

                                result = appointment_agent(
                                    customer_name=name,
                                    phone=phone,
                                    slot_id=slot_id,
                                    confirmed=confirmed,
                                    language=language
                                )

                                if result["success"]:

                                    st.session_state.booking_success = (
                                        result
                                    )

                                    st.rerun()

                                else:

                                    st.warning(
                                        result["message"]
                                    )

                            except Exception:

                                st.error(
                                    "Unable to complete the booking."
                                )

        with right:

            selected_doctor = doctors[
                doctors["doctor_id"] == doctor_id
            ].iloc[0]

            with st.container(border=True):

                section_label("SPECIALIST DETAILS")

                st.header(
                    selected_doctor["doctor_name"]
                )

                st.write(
                    selected_doctor["specialization"]
                )

                st.metric(
                    "Consultation Fee",
                    f"₹{selected_doctor['consultation_fee']}"
                )

                st.write(
                    "Languages:",
                    selected_doctor["languages"]
                )

                st.write(
                    "Available Slots:",
                    len(slots)
                )

        st.subheader("Available Schedule")

        st.dataframe(
            slots,
            use_container_width=True,
            hide_index=True
        )

    with records_tab:

        appointments = get_appointments()

        status = st.selectbox(
            "Filter Appointment Status",
            ["All"] + sorted(
                appointments["status"].unique().tolist()
            )
        )

        if status != "All":

            appointments = appointments[
                appointments["status"] == status
            ]

        st.dataframe(
            appointments,
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# PAGE 4 — DOCTOR DIRECTORY
# =====================================================

elif page == "✚ Doctor Directory":

    st.title("Medical Specialists")

    st.caption(
        "Explore available doctors, specialties and consultation fees."
    )

    doctors = get_doctors()

    c1, c2 = st.columns(2)

    with c1:

        search = st.text_input(
            "Search Specialists",
            placeholder="Search doctor or specialization"
        )

    with c2:

        specialization = st.selectbox(
            "Department",
            ["All"] + sorted(
                doctors["specialization"].unique().tolist()
            )
        )

    if search:

        doctors = doctors[
            doctors["doctor_name"].str.contains(
                search,
                case=False,
                regex=False
            )
            |
            doctors["specialization"].str.contains(
                search,
                case=False,
                regex=False
            )
        ]

    if specialization != "All":

        doctors = doctors[
            doctors["specialization"] == specialization
        ]

    st.caption(
        f"{len(doctors)} specialists found"
    )

    for start in range(0, len(doctors), 3):

        columns = st.columns(3)

        for column, (_, doctor) in zip(
            columns,
            doctors.iloc[start:start + 3].iterrows()
        ):

            with column:

                name = escape(
                    str(doctor["doctor_name"])
                )

                specialty = escape(
                    str(doctor["specialization"])
                )

                languages = escape(
                    str(doctor["languages"])
                )

                fee = escape(
                    str(doctor["consultation_fee"])
                )

                initials = "".join(
                    word[0]
                    for word in name.split()
                    if word != "Dr."
                )[:2].upper()

                st.markdown(
                    f"""
                    <div class="doctor-card">

                        <div class="doctor-avatar">
                            {initials}
                        </div>

                        <div class="doctor-name">
                            {name}
                        </div>

                        <div class="doctor-specialty">
                            {specialty}
                        </div>

                        <div class="doctor-fee">
                            ₹{fee}
                        </div>

                        <div style="
                            color:#94B8A8;
                            font-size:12px;">
                            Languages: {languages}
                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True
                )


# =====================================================
# PAGE 5 — BUSINESS ANALYTICS
# =====================================================

elif page == "▥ Business Analytics":

    st.title("Operational Intelligence")

    st.caption(
        "Transform reception data into actionable business insights."
    )

    appointments = get_appointments()

    stats = get_statistics()

    total = stats["appointments"]

    completed = len(
        appointments[
            appointments["status"] == "Completed"
        ]
    )

    cancelled = len(
        appointments[
            appointments["status"] == "Cancelled"
        ]
    )

    completion_rate = (
        round(completed / total * 100, 1)
        if total else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(
            "📋",
            "Total Appointments",
            total,
            "All recorded appointments"
        )

    with c2:

        metric_card(
            "✓",
            "Completed",
            completed,
            "Finished consultations"
        )

    with c3:

        metric_card(
            "◉",
            "Completion Rate",
            f"{completion_rate}%",
            "Share of all appointments"
        )

    with c4:

        metric_card(
            "↗",
            "Cancelled",
            cancelled,
            "Cancelled appointments"
        )

    left, right = st.columns(2)

    with left:

        with st.container(border=True):

            section_label("APPOINTMENT PERFORMANCE")

            st.subheader("Status Distribution")

            status_chart = (
                appointments["status"]
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Appointments")
            )

            st.bar_chart(
                status_chart,
                x="Status",
                y="Appointments",
                color="#10B981"
            )

    with right:

        with st.container(border=True):

            section_label("DEPARTMENT PERFORMANCE")

            st.subheader("Appointments by Specialty")

            specialty_chart = (
                appointments["specialization"]
                .value_counts()
                .rename_axis("Specialization")
                .reset_index(name="Appointments")
            )

            st.bar_chart(
                specialty_chart,
                x="Specialization",
                y="Appointments",
                color="#D4AF37"
            )

    with st.container(border=True):

        section_label("HISTORICAL ANALYTICS")

        st.subheader("Appointment Trends")

        trends = (
            appointments
            .groupby("appointment_date")
            .size()
            .reset_index(name="Appointments")
        )

        st.line_chart(
            trends,
            x="appointment_date",
            y="Appointments",
            color="#6EE7B7"
        )

    st.download_button(
        "Download Business Report",
        data=appointments.to_csv(index=False),
        file_name="voicedesk_business_report.csv",
        mime="text/csv"
    )


# =====================================================
# PAGE 6 — AI ARCHITECTURE
# =====================================================

elif page == "⬡ AI Architecture":

    st.title("Intelligence Architecture")

    st.caption(
        "Explore the specialized agents powering VoiceDesk AI."
    )

    st.graphviz_chart("""
    digraph VoiceDesk {

        rankdir=TB;

        bgcolor="#071410";

        node [
            shape=box,
            style="rounded,filled",
            fillcolor="#123D30",
            fontcolor="#F1F5F9",
            color="#10B981",
            margin="0.2,0.15"
        ];

        edge [
            color="#6EE7B7",
            fontcolor="#F1F5F9"
        ];

        Customer [label="Customer"];

        Speech [label="Speech Recognition"];

        Text [label="Text Input"];

        Intent [label="Intent Classification"];

        Knowledge [label="Knowledge Agent"];

        Doctors [label="Doctor Agent"];

        Availability [label="Availability Agent"];

        Booking [label="Booking Request"];

        Support [label="Human Support Flag"];

        Emergency [label="Emergency Guidance"];

        Response [label="Response Generation"];

        Confirm [
            label="Customer Confirmation",
            color="#D4AF37"
        ];

        Database [
            label="SQLite Database",
            color="#D4AF37"
        ];

        Voice [label="Voice Generation"];

        Output [label="Customer Response"];

        Customer -> Speech;

        Customer -> Text;

        Speech -> Intent;

        Text -> Intent;

        Intent -> Knowledge;

        Intent -> Doctors;

        Intent -> Availability;

        Intent -> Booking;

        Intent -> Support;

        Intent -> Emergency;

        Knowledge -> Response;

        Doctors -> Response;

        Availability -> Response;

        Booking -> Response;

        Support -> Response;

        Booking -> Confirm;

        Confirm -> Database;

        Response -> Voice;

        Voice -> Output;

        Response -> Output;

        Emergency -> Output;
    }
    """)

    section_label("ENGINEERING STACK")

    st.subheader("Technologies powering the platform")

    technologies = [
        (
            "🐍",
            "Python",
            "Core application development"
        ),
        (
            "🧠",
            "Azure OpenAI",
            "Conversational intelligence"
        ),
        (
            "⬡",
            "LangGraph",
            "Agent workflow orchestration"
        ),
        (
            "🎙️",
            "Faster Whisper",
            "Speech recognition"
        ),
        (
            "🔊",
            "Edge TTS",
            "Multilingual voice synthesis"
        ),
        (
            "◈",
            "SQLite",
            "Persistent appointment storage"
        ),
        (
            "📊",
            "Pandas",
            "Data processing and analytics"
        ),
        (
            "▥",
            "Streamlit",
            "Interactive dashboard"
        )
    ]

    for start in range(0, len(technologies), 4):

        columns = st.columns(4)

        for column, technology in zip(
            columns,
            technologies[start:start + 4]
        ):

            with column:

                feature_card(*technology)


# =====================================================
# PAGE 7 — PERSONALIZED DEVELOPER PROFILE
# =====================================================

elif page == "◎ Developer Profile":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">
            MEET THE DEVELOPER
        </div>
        <h1>Sai Reddy</h1>
        <p>
            Agentic AI & Generative AI Developer |
            Intelligent Automation |
            Multi-Agent Systems |
            AI Application Development
        </p>
        <span class="status-badge">
            Open to Opportunities
        </span>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("About the Developer")

    st.write("""
    Passionate about engineering intelligent AI systems
    that transform complex business challenges into
    practical applications.

    My portfolio focuses on autonomous AI agents,
    enterprise RAG systems, intelligent workflow
    automation and conversational AI applications.
    """)

    st.subheader("Featured AI Projects")

    c1, c2, c3 = st.columns(3)

    with c1:

        feature_card(
            "🧠",
            "KnowledgeMind AI",
            "Enterprise retrieval-augmented "
            "generation and knowledge intelligence."
        )

    with c2:

        feature_card(
            "⬡",
            "AgentForce AI",
            "Autonomous multi-agent business "
            "intelligence and decision workflows."
        )

    with c3:

        feature_card(
            "🎙️",
            "VoiceDesk AI",
            "Intelligent multilingual voice "
            "receptionist and appointment management."
        )

    st.subheader("Technical Focus")

    skills = [
        "Agentic AI",
        "Generative AI",
        "Multi-Agent Systems",
        "LangGraph",
        "LangChain",
        "Azure OpenAI",
        "RAG",
        "Python",
        "n8n Automation",
        "Voice AI",
        "Streamlit",
        "AI Application Development"
    ]

    skill_html = "".join(
        f"""
        <span style="
            display:inline-block;
            background:#102820;
            border:1px solid #245044;
            color:#6EE7B7;
            padding:9px 15px;
            border-radius:25px;
            margin:5px;
            font-size:13px;">
            {skill}
        </span>
        """
        for skill in skills
    )

    st.markdown(
        skill_html,
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Professional Mission")

    st.write("""
    Building intelligent AI applications that can
    understand, reason, collaborate and perform
    meaningful business tasks.
    """)

    st.info(
        "Building Today. Innovating Tomorrow. "
        "Engineering the Future with AI."
    )


# =====================================================
# GLOBAL FOOTER
# =====================================================

st.divider()

st.markdown("""
<div class="footer">
    VOICEDESK AI
    &nbsp; • &nbsp;
    INTELLIGENT RECEPTION PLATFORM
    &nbsp; • &nbsp;
    DESIGNED BY SAI REDDY
    <br><br>
    Portfolio Project 03 | Agentic AI & Automation Engineering
</div>
""", unsafe_allow_html=True)
