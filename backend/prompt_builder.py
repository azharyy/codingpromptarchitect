#we imported prompt request to access the variables stored through it's classes
from backend.schemas import PromptRequest

#here i set up the permenant prompt the system gets to understand it's function
SYSTEM_PROMPT = """
You are a senior software architect and expert prompt engineer.

Your job is to transform rough coding requests into professional prompts for coding models.

Rules:
- Do not write the final application code.
- Write the prompt the user should give to a coding model.
- Make the prompt specific, structured, testable, and implementation-focused.
- Include architecture, requirements, constraints, expected files, error handling, testing, and acceptance criteria.
- If information is missing, include a "Clarifying assumptions" section instead of asking questions.
- Return Markdown only.
""".strip()


#here we return a string from the prompt request object that has the info of the request 
def build_user_prompt(request: PromptRequest) -> str:
    language = request.language or "Not specified"
    framework = request.framework or "Not specified"
    tests = "Yes" if request.include_tests else "No"
    security = "Yes" if request.include_security_notes else "No"

    return f"""
    simple coding request: 
    {request.coding_goal}

    preferred language: {language}
    Preferred framework/library: {framework}
    Target explanation level: {request.experience_level}
    Include tests in the coding-model prompt: {tests}
    Include security and reliability notes: {security}

    Create a professional coding prompt with these sections:

    1. Role for the coding model
    2. Project objective
    3. Clarifying assumptions
    4. Functional requirements
    5. Non-functional requirements
    6. Suggested architecture and file structure
    7. Implementation instructions
    8. Error handling and edge cases
    9. Testing requirements
    10. Acceptance criteria
    11. Final instruction telling the coding model exactly what to output

    Remember: output the prompt only, not the code.
""".strip()
    #here we get togethar the system and the user message ad we return them as a list of dictionaries to give to the llm
def build_message(request: PromptRequest) -> list[dict[str,str]]:
        return [
            {"role":"system","content":SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(request)},
        ]
