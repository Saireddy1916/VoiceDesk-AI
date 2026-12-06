from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from src.agents import (
    classify_intent,
    knowledge_agent,
    doctor_agent,
    availability_agent,
    human_support_agent,
    emergency_agent,
    generate_response
)

from src.database import initialize_database


# WORKFLOW STATE

class VoiceDeskState(TypedDict, total=False):

    message: str
    history: list
    language: str
    intent: str
    doctor_id: str
    context: str
    response: str
    human_required: bool
    booking_required: bool


# CLASSIFICATION NODE

def classify_node(state):

    result = classify_intent(
        state["message"],
        state.get("history", [])
    )

    return {
        "intent": result.intent,
        "doctor_id": result.doctor_id,
        "human_required": False,
        "booking_required": False
    }


# KNOWLEDGE NODE

def knowledge_node(state):

    return {
        "context": knowledge_agent()
    }


# DOCTOR NODE

def doctor_node(state):

    return {
        "context": doctor_agent()
    }


# AVAILABILITY NODE

def availability_node(state):

    return {
        "context": availability_agent(
            state.get("doctor_id")
        )
    }


# BOOKING NODE

def booking_node(state):

    slots = availability_agent(
        state.get("doctor_id")
    )

    return {
        "booking_required": True,

        "context": (
            "Available appointment slots:\n"
            + slots
            + "\nAsk the customer to select a slot "
            "and confirm through the booking form. "
            "No appointment has been booked yet."
        )
    }


# HUMAN SUPPORT NODE

def support_node(state):

    return {
        "context": human_support_agent(),
        "human_required": True
    }


# EMERGENCY NODE

def emergency_node(state):

    return {
        "response": emergency_agent(
            state.get("language", "English")
        ),
        "human_required": True
    }


# RESPONSE NODE

def response_node(state):

    response = generate_response(
        message=state["message"],
        context=state.get("context", ""),
        history=state.get("history", []),
        language=state.get("language", "English")
    )

    return {
        "response": response
    }


# CONDITIONAL ROUTING

def route_intent(state):

    return state["intent"]


# BUILD LANGGRAPH WORKFLOW

def build_workflow():

    graph = StateGraph(VoiceDeskState)

    graph.add_node("classify", classify_node)

    graph.add_node("knowledge", knowledge_node)

    graph.add_node("doctor", doctor_node)

    graph.add_node("availability", availability_node)

    graph.add_node("booking", booking_node)

    graph.add_node("support", support_node)

    graph.add_node("emergency", emergency_node)

    graph.add_node("response", response_node)

    graph.add_edge(START, "classify")

    graph.add_conditional_edges(
        "classify",
        route_intent,
        {
            "general": "knowledge",
            "doctor_search": "doctor",
            "availability": "availability",
            "booking": "booking",
            "human_support": "support",
            "emergency": "emergency"
        }
    )

    graph.add_edge("knowledge", "response")

    graph.add_edge("doctor", "response")

    graph.add_edge("availability", "response")

    graph.add_edge("booking", "response")

    graph.add_edge("support", "response")

    graph.add_edge("emergency", END)

    graph.add_edge("response", END)

    return graph.compile()


workflow = build_workflow()


# RUN RECEPTIONIST

def run_receptionist(
    message,
    history=None,
    language="English"
):

    initialize_database()

    result = workflow.invoke({
        "message": message,
        "history": history or [],
        "language": language
    })

    return result


# TEST WORKFLOW

if __name__ == "__main__":

    print("\nVoiceDesk AI is ready!")
    print("Type exit to stop.\n")

    history = []

    while True:

        message = input("Customer: ")

        if message.lower().strip() == "exit":

            break

        if not message.strip():

            continue

        try:

            result = run_receptionist(
                message,
                history
            )

            response = result["response"]

            print("\nIntent:", result["intent"])

            print("VoiceDesk AI:", response, "\n")

            history.append({
                "role": "user",
                "content": message
            })

            history.append({
                "role": "assistant",
                "content": response
            })

        except Exception as error:

            print("Error:", error)
            