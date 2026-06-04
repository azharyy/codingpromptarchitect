import os

import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()

DEFAULT_API_URL = "http://127.0.0.1:8000/api/v1/prompts/generate"
API_URL = os.getenv("BACKEND_API_URL", DEFAULT_API_URL)


st.set_page_config(
    page_title="Coding Prompt Architect",
    page_icon="🧠",
    layout="centered",
)


if "generated_prompt" not in st.session_state:
    st.session_state.generated_prompt = ""


st.title("Coding Prompt Architect")
st.write(
    "Turn a rough coding idea into a structured, professional prompt "
    "that can be given to another coding model."
)


with st.form("prompt_generator_form"):
    coding_goal = st.text_area(
        "What code do you want the other AI model to write?",
        placeholder=(
            "Example: Build a FastAPI login system with JWT authentication, "
            "SQLite storage, password hashing, and tests."
        ),
        height=160,
        max_chars=3000,
    )

    language = st.text_input(
        "Preferred programming language",
        placeholder="Example: Python, JavaScript, TypeScript",
    )

    framework = st.text_input(
        "Preferred framework or library",
        placeholder="Example: FastAPI, React, Django, Flask",
    )

    experience_level = st.selectbox(
        "Target explanation level",
        options=["beginner", "intermediate", "advanced"],
        index=1,
    )

    include_tests = st.checkbox(
        "Ask the coding model to include tests",
        value=True,
    )

    include_security_notes = st.checkbox(
        "Ask the coding model to include security and reliability notes",
        value=True,
    )

    submitted = st.form_submit_button("Generate professional prompt")


if submitted:
    if len(coding_goal.strip()) < 5:
        st.warning("Enter a clearer coding request with at least 5 characters.")
    else:
        payload = {
            "coding_goal": coding_goal.strip(),
            "language": language.strip() or None,
            "framework": framework.strip() or None,
            "experience_level": experience_level,
            "include_tests": include_tests,
            "include_security_notes": include_security_notes,
        }

        with st.spinner("Generating professional prompt..."):
            try:
                response = requests.post(
                    API_URL,
                    json=payload,
                    timeout=60,
                )
                response.raise_for_status()
                data = response.json()

            except requests.exceptions.ConnectionError:
                st.error(
                    "Could not connect to the FastAPI backend. "
                    "Make sure it is running on http://127.0.0.1:8000."
                )

            except requests.exceptions.Timeout:
                st.error("The backend took too long to respond. Try again.")

            except requests.exceptions.HTTPError:
                st.error(f"Backend returned an error: {response.text}")

            except requests.exceptions.RequestException as exc:
                st.error(f"Request failed: {exc}")

            else:
                st.session_state.generated_prompt = data["professional_prompt"]


if st.session_state.generated_prompt:
    st.subheader("Generated professional prompt")

    st.text_area(
        "Copy this prompt into your coding model:",
        value=st.session_state.generated_prompt,
        height=450,
    )

    st.download_button(
        label="Download prompt as .txt",
        data=st.session_state.generated_prompt,
        file_name="professional_coding_prompt.txt",
        mime="text/plain",
    )