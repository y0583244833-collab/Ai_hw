import truststore; truststore.inject_into_ssl()
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from readme_tools import SYSTEM, QUESTION, list_files, read_file, save_readme

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


def ask(question: str) -> str:
    chat = client.chats.create(
        model=os.environ["GEMINI_MODEL"],
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM,
            tools=[list_files, read_file, save_readme],  # פונקציות פייתון רגילות
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                maximum_remote_calls=30  # הגנה מלולאה אינסופית
            ),
        ),
    )
    return chat.send_message(question).text


if __name__ == "__main__":
    print(ask(QUESTION))
