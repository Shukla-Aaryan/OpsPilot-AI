
import os
import requests
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="OpsPilot AI",
    page_icon="🤖",
    layout="wide"
)

# Backend URL
API_URL = os.getenv(
    "BACKEND_API_URL",
    "http://localhost:8000"
)

# Application heading
st.title("🤖 OpsPilot AI")

st.subheader("Enterprise IT Operations Assistant")

st.write(
    "Your intelligent assistant for IT operations, "
    "knowledge management and automation."
)

st.divider()

# Sidebar
with st.sidebar:
    st.title("OpsPilot")
    st.write("Navigation")

    page = st.radio(
        "Select Module",
        [
            "Dashboard",
            "AI Assistant",
            "Knowledge Base",
            "Ticket Management",
            "Asset Management"
        ]
    )

# Dashboard
if page == "Dashboard":

    st.header("Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tickets", "0")
    col2.metric("Managed Assets", "0")
    col3.metric("Knowledge Documents", "0")

    st.info(
        "Welcome to OpsPilot AI. "
        "Your operations dashboard is being initialized."
    )

# AI Assistant
elif page == "AI Assistant":

    st.header("AI Assistant")

    question = st.text_input(
        "Ask OpsPilot something"
    )

    if st.button("Submit Question"):

        if question.strip():
            st.info(
                "AI Assistant will be implemented "
                "in Phase 2 and Phase 4."
            )
        else:
            st.warning("Please enter a question.")

# Knowledge Base
elif page == "Knowledge Base":

    st.header("Knowledge Base")

    st.info(
        "Document upload and RAG functionality "
        "will be implemented in Phase 2."
    )

# Ticket Management
elif page == "Ticket Management":

    st.header("Ticket Management")

    st.info(
        "Ticket management will be implemented "
        "in Phase 3."
    )

# Asset Management
elif page == "Asset Management":

    st.header("Asset Management")

    st.info(
        "Asset management will be implemented "
        "in Phase 3."
    )

st.divider()

# Backend connection status
st.subheader("System Status")

try:
    response = requests.get(
        f"{API_URL}/api/v1/health",
        timeout=5
    )

    if response.status_code == 200:
        data = response.json()

        st.success("Backend: Connected")
        st.success(f"Database: {data['database']}")

    else:
        st.error("Backend or database is unhealthy.")

except requests.RequestException:
    st.error("Backend: Disconnected")
