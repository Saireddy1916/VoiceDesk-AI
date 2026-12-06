# 🎙️ VoiceDesk AI

### Intelligent Multilingual AI Receptionist & Appointment Management Platform

**Designed and Developed by Sai Reddy**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)
![Azure](https://img.shields.io/badge/Azure-OpenAI-0078D4?style=for-the-badge&logo=microsoftazure)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-10B981?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite)
![Whisper](https://img.shields.io/badge/Faster_Whisper-Speech_AI-D4AF37?style=for-the-badge)
![Pytest](https://img.shields.io/badge/Pytest-20_Test_Cases-0A9EDC?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Portfolio_MVP-10B981?style=for-the-badge)

---

## 📖 Project Overview

VoiceDesk AI is an intelligent multilingual AI receptionist 
platform designed to automate customer interactions, 
hospital information retrieval, appointment scheduling 
and reception operations.

I developed this project to explore how Agentic AI, 
Generative AI, speech recognition, voice synthesis and 
intelligent workflow orchestration can work together 
to solve real-world business challenges.

The application combines specialized AI agents, 
structured business data, persistent appointment storage 
and an interactive healthcare dashboard.

Unlike a traditional chatbot, VoiceDesk AI is designed 
to understand customer intent, route requests to 
specialized agents, retrieve business information 
and facilitate confirmed actions.

---

## 🎯 Business Problem

Traditional reception operations often face challenges 
such as:

- Repetitive customer enquiries
- Manual appointment scheduling
- Limited multilingual communication
- Appointment booking conflicts
- Customer waiting times
- Fragmented customer information
- Lack of operational analytics

VoiceDesk AI demonstrates an intelligent automation 
approach to these challenges.

---

## ✨ Key Features

- Intelligent AI Receptionist
- Multi-Agent Workflow Orchestration
- Customer Intent Classification
- Speech-to-Text Conversion
- Text-to-Speech Generation
- Multilingual Conversations
- Male and Female Voice Selection
- Doctor Information Retrieval
- Real-Time Database Availability Checks
- Appointment Confirmation Workflow
- Duplicate Booking Prevention
- Customer Registration
- Session-Based Conversation Memory
- Human Assistance Recommendation
- Emergency Guidance
- Business Intelligence Dashboard
- Appointment Report Export
- Interactive System Architecture
- Personalized Developer Profile
- Automated Test Suite

---

## 🌐 Supported Languages

| Language | Female Voice | Male Voice |
|----------|--------------|------------|
| English | Neerja | Prabhat |
| Hindi | Swara | Madhur |
| Telugu | Shruti | Mohan |

The platform supports six voice configurations 
through its text-to-speech integration.

---

## 🧠 Multi-Agent Architecture

VoiceDesk AI uses LangGraph to coordinate specialized 
AI workflow components.

| Agent | Responsibility |
|-------|----------------|
| Intent Classification Agent | Understand customer requests |
| Knowledge Agent | Retrieve hospital FAQ information |
| Doctor Agent | Retrieve doctor details |
| Availability Agent | Check appointment availability |
| Appointment Agent | Process confirmed appointment bookings |
| Human Support Agent | Recommend human assistance |
| Emergency Guidance Agent | Provide predefined emergency guidance |
| Response Generation Agent | Generate contextual responses |

---

## 🏗️ System Architecture

```mermaid
flowchart TD

    A[Customer] --> B[Voice Input]
    A --> C[Text Input]

    B --> D[Faster Whisper]

    D --> E[Intent Classification]
    C --> E

    E --> F[Knowledge Agent]
    E --> G[Doctor Agent]
    E --> H[Availability Agent]
    E --> I[Booking Request]
    E --> J[Human Support]
    E --> K[Emergency Guidance]

    F --> L[Response Generation]
    G --> L
    H --> L
    I --> L
    J --> L

    I --> M[Customer Confirmation Form]
    M --> N[Appointment Agent]
    N --> O[SQLite Database]

    L --> P[Text Response]
    L --> Q[Edge TTS]

    Q --> R[Voice Response]
    K --> P
```

---

## ⚙️ Application Workflow

1. Customer provides voice or text input.
2. Faster Whisper transcribes recorded speech.
3. Azure OpenAI classifies customer intent.
4. LangGraph routes the request to the appropriate node.
5. Specialized agents retrieve relevant business data.
6. The response generation component produces an answer.
7. Edge TTS optionally generates a spoken response.
8. Appointment requests are directed to a booking form.
9. Confirmed bookings are stored in SQLite.
10. The dashboard displays updated operational statistics.

---

## 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| Programming | Python 3.11 |
| Generative AI | Azure OpenAI |
| Agent Framework | LangChain |
| Agent Orchestration | LangGraph |
| Speech Recognition | Faster Whisper |
| Voice Generation | Edge TTS |
| Database | SQLite |
| Data Processing | Pandas |
| Data Validation | Pydantic |
| Frontend | Streamlit |
| UI Styling | HTML and CSS |
| Automated Testing | Pytest |
| Test Coverage | Pytest-Cov |
| Package Management | uv |
| Version Control | Git and GitHub |
| Development Environment | VS Code |

---

## 📊 Dataset Overview

The application uses synthetic healthcare reception 
data for a fictional organization named CarePlus Health Center.

| Dataset | Records |
|---------|--------:|
| Doctors | 10 |
| Customers | 20 |
| Historical Appointments | 20 |
| Frequently Asked Questions | 25 |
| Appointment Slots | 30 |
| Total | 105 |

All records are fictional and intended exclusively 
for demonstration and development.

---

## 🗄️ Database Architecture

```mermaid
erDiagram

    DOCTORS ||--o{ AVAILABILITY : provides
    DOCTORS ||--o{ APPOINTMENTS : attends
    CUSTOMERS ||--o{ APPOINTMENTS : books

    DOCTORS {
        string doctor_id
        string doctor_name
        string specialization
        float consultation_fee
        string languages
    }

    CUSTOMERS {
        string customer_id
        string customer_name
        string phone
        string email
        string preferred_language
    }

    APPOINTMENTS {
        string appointment_id
        string customer_id
        string doctor_id
        string appointment_date
        string appointment_time
        string status
    }

    AVAILABILITY {
        string slot_id
        string doctor_id
        string date
        string time
        string status
    }

    FAQ {
        string faq_id
        string question
        string answer
    }
```

The diagram represents logical relationships within 
the application's database model.

---

## 🎨 UI/UX Design

VoiceDesk AI features a personalized premium healthcare 
dashboard built with Streamlit and custom CSS.

### Visual Identity

| Design Element | Colour |
|----------------|--------|
| Deep Forest Background | #071410 |
| Dark Emerald Sidebar | #0B211B |
| Emerald Green Accent | #10B981 |
| Champagne Gold | #D4AF37 |
| Mint Green | #6EE7B7 |
| Pearl White | #F1F5F9 |

### Dashboard Modules

1. Command Center
2. AI Receptionist
3. Appointment Management
4. Doctor Directory
5. Business Analytics
6. AI Architecture
7. Developer Profile

---

## 📸 Application Screenshots

### Command Center

<!-- Add screenshots/dashboard.png here -->

### AI Receptionist

<!-- Add screenshots/receptionist.png here -->

### Appointment Management

<!-- Add screenshots/appointments.png here -->

### Doctor Directory

<!-- Add screenshots/doctors.png here -->

### Business Analytics

<!-- Add screenshots/analytics.png here -->

### Multi-Agent Architecture

<!-- Add screenshots/architecture.png here -->

---

## 📁 Project Structure

```text
VoiceDesk-AI/
│
├── data/
│   ├── doctors.csv
│   ├── customers.csv
│   ├── appointments.csv
│   ├── faq.csv
│   └── availability.csv
│
├── src/
│   ├── __init__.py
│   ├── llm.py
│   ├── speech.py
│   ├── voice.py
│   ├── database.py
│   ├── agents.py
│   └── workflow.py
│
├── tests/
│   └── test_agents.py
│
├── screenshots/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── generate_data.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/VoiceDesk-AI.git
cd VoiceDesk-AI
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

```env
AZURE_OPENAI_API_KEY=your_api_key
AZURE_OPENAI_ENDPOINT=your_resource_endpoint
AZURE_OPENAI_DEPLOYMENT=your_model_deployment
```

Never commit your actual API credentials.

### 4. Generate Sample Data

```bash
uv run python generate_data.py
```

### 5. Initialize Database

```bash
uv run python -m src.database
```

### 6. Test Azure OpenAI Connection

```bash
uv run python -m src.llm
```

### 7. Launch Application

```bash
uv run streamlit run app.py --server.port 8506
```

Open:

```text
http://localhost:8506
```

---

## 🧪 Automated Testing

The project includes 20 automated test cases covering:

- Database initialization
- Doctor information retrieval
- Specialization search
- Appointment availability
- Customer registration
- Duplicate customer prevention
- Appointment booking
- Duplicate booking prevention
- Invalid customer handling
- Invalid appointment handling
- Explicit booking confirmation
- FAQ retrieval
- Emergency guidance
- Multilingual configuration
- Workflow construction
- Intent routing

Run the test suite:

```bash
uv run python -m pytest tests/ -v
```

Generate coverage:

```bash
uv run python -m pytest tests/ --cov=src --cov-report=html
```

Automated tests use an isolated temporary database.

Live Azure responses, microphone recording and voice
generation require separate integration testing.

---

## 🔐 Security and Responsible AI

The project demonstrates responsible AI design through:

- Environment-based API credential management
- Parameterized SQL queries
- Explicit confirmation before appointment booking
- Transaction-based duplicate slot prevention
- Synthetic healthcare datasets
- Temporary recording cleanup
- Generated voice file cleanup
- Restrictions on medical diagnosis and prescriptions
- Human assistance recommendations

This application is a portfolio demonstration.

It is not a production medical system and should not 
be used to process real patient information.

---

## 💡 Engineering Decisions

### LangGraph

Selected for structured agent workflow orchestration 
and conditional routing.

### SQLite

Selected for lightweight persistent storage without 
requiring paid database infrastructure.

### Faster Whisper

Selected for local speech recognition with CPU support.

### Azure OpenAI

Selected for contextual response generation and 
structured intent classification.

### Streamlit

Selected to create an interactive AI application 
with a customized professional dashboard.

### Edge TTS

Selected to demonstrate multilingual voice synthesis 
without building a separate speech model.

---

## ⚠️ Current Limitations

- Browser-based recorded conversations rather than live calls
- Session-based conversation memory
- No production authentication or role-based access
- No automatic transfer to human operators
- Synthetic healthcare datasets only
- Online voice generation depends on service availability
- Azure OpenAI usage may incur costs
- Emergency classification is not clinically validated

---

## 🔮 Future Development Roadmap

- Real-Time Streaming Voice Conversations
- Inbound and Outbound Telephone Integration
- SIP and WebRTC Integration
- Persistent Conversation Memory
- Automated Call Summaries
- Customer Relationship Management Integration
- MCP Tool Integration
- Agent-to-Agent Communication
- FastAPI Backend
- PostgreSQL Database
- Docker Containerization
- GitHub Actions CI/CD
- Azure Cloud Deployment
- Agent Monitoring and Evaluation
- Authentication and Role-Based Access
- Human-in-the-Loop Workflows
- Enterprise Security Controls

---

## 👨‍💻 About the Developer

### Sai Reddy

Agentic AI | Generative AI | Intelligent Automation

I am passionate about developing intelligent AI 
applications that solve real-world business challenges.

My technical interests include:

- Agentic AI Engineering
- Generative AI Engineering
- Autonomous Multi-Agent Systems
- Retrieval-Augmented Generation
- Intelligent Business Automation
- Conversational AI
- Voice AI Applications
- AI Application Development
- Cloud AI Integration

### Featured Portfolio Projects

| Project | Description |
|---------|-------------|
| KnowledgeMind AI | Enterprise RAG System |
| AgentForce AI | Autonomous Multi-Agent Business Intelligence |
| VoiceDesk AI | Intelligent Voice Receptionist |
| SocialPilot AI | AI Social Media Automation |

### Connect With Me

- GitHub: https://github.com/YOUR_USERNAME
- LinkedIn: YOUR_LINKEDIN_PROFILE_URL

---

## 📌 Project Classification

**Domain:** Agentic AI, Voice AI and Intelligent Automation

**Industry Use Case:** Healthcare Reception Management

**Project Type:** End-to-End AI Portfolio Application

**Developer:** Sai Reddy

---

### Building Today. Innovating Tomorrow. Engineering the Future with AI.

⭐ If you find this project useful, consider starring the repository.