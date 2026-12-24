from typing import Literal
from ollama import chat
from pydantic import BaseModel
from src.tools.app_control import extract_app_name, OpenApps

class RouteDecision(BaseModel):
    intent: Literal["OPEN_APP", "OPEN_FOLDER", "UNKNOWN"]
    target: str

# example = RouteDecision(intent="OPEN_APP", target="discord")
# print(example.intent)
# print(example.target)

def route_command(user_text: str) -> RouteDecision:
    response = chat(
        model="llama3.2:1b", # replace with your exact name from `ollama list`
        messages=[
            {
                "role": "system",
                "content": (
                    "Classify the user's command. "
                    "Return OPEN_APP to launch an app, "
                    "OPEN_FOLDER to open a folder, "
                    "or UNKNOWN for anything else."
                ),
            },
            {"role": "user", "content": user_text},
        ],
        format=RouteDecision.model_json_schema(),
        options={"temperature": 0},
    )

    raw_json = response.message.content

    try:
        decision = RouteDecision.model_validate_json(raw_json)
        return decision
    except Exception:
        return RouteDecision(intent="UNKNOWN", target="")

tests = [
    "open discord",
    "open my downloads folder",
    "what is the weather today",
    "uhh nevermind",
]

for text in tests:
    result = route_command(text)
    print(result.intent)
    print(result.target, "\n")

# text = ""

# result = route_command(text)
# print(text, "->", result.intent, "|", result.target)

# if result.intent == "OPEN_APP":
#     text = text.strip()
#     if not text:
#         print("skipping open_app: empty_app_name")

#     else:
#         app_name = extract_app_name(result.target)
#         print(f"cleaned --> {app_name} | {repr(app_name)}")
        
#         launcher = OpenApps(app_name)
#         launcher.open_app()
