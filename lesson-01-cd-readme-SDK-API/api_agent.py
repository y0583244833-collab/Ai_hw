import truststore; truststore.inject_into_ssl()
import os
import requests
from dotenv import load_dotenv
from readme_tools import SYSTEM, QUESTION, list_files, read_file, save_readme

load_dotenv()
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{os.environ['GEMINI_MODEL']}:generateContent"
HEADERS = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}

# 1. מיפוי: שם שהמודל מחזיר -> פונקציה אמיתית
FUNCTIONS = {"list_files": list_files, "read_file": read_file, "save_readme": save_readme}

# 2. תיאור הכלים ב-JSON, ידנית
TOOLS = [{"functionDeclarations": [
    {
        "name": "list_files",
        "description": "מחזיר את רשימת קבצי הקוד בפרויקט.",
    },
    {
        "name": "read_file",
        "description": "קורא קובץ אחד מהפרויקט, לפי נתיב שהופיע ב-list_files.",
        "parameters": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
        },
    },
    {
        "name": "save_readme",
        "description": "שומר את ה-README המוכן בפורמט Markdown.",
        "parameters": {
            "type": "object",
            "properties": {"content": {"type": "string"}},
            "required": ["content"],
        },
    },
]}]


# 3. בקשת HTTP אחת
def call_model(contents: list) -> dict:
    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM}]},
        "contents": contents,
        "tools": TOOLS,
    }
    res = requests.post(URL, headers=HEADERS, json=body, timeout=120)
    if not res.ok:
        raise RuntimeError(f"שגיאה {res.status_code}: {res.text}")
    return res.json()["candidates"][0]["content"]


# 4. לולאת הסוכן
def ask(question: str) -> str:
    contents = [{"role": "user", "parts": [{"text": question}]}]

    for step in range(1, 31):  # הגנה מלולאה אינסופית
        print(f"סיבוב {step}")
        message = call_model(contents)
        contents.append(message)  # שומרים את תשובת המודל כמו שהיא

        calls = [p["functionCall"] for p in message["parts"] if "functionCall" in p]
        if not calls:  # אין בקשה לכלי = זו התשובה הסופית
            return "".join(p.get("text", "") for p in message["parts"])

        results = []
        for call in calls:
            output = FUNCTIONS[call["name"]](**call.get("args", {}))
            answer = {"name": call["name"], "response": output}
            if "id" in call:
                answer["id"] = call["id"]  # מחבר בין הבקשה לתוצאה
            results.append({"functionResponse": answer})
        contents.append({"role": "user", "parts": results})

    raise RuntimeError("הסוכן עבר את מספר הצעדים המותר")


if __name__ == "__main__":
    print(ask(QUESTION))
