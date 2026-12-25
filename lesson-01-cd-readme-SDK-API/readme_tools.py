import os
import sys
from pathlib import Path

# התיקייה לסריקה מגיעה משורת הפקודה
ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SKIP_DIRS = {"node_modules", "bin", "obj", "dist", "build", "venv", "__pycache__"}
CODE_TYPES = {".py", ".js", ".jsx", ".ts", ".tsx", ".cs", ".csproj", ".java",
              ".cpp", ".h", ".html", ".css", ".sql", ".md", ".txt"}
CODE_NAMES = {"package.json", "pom.xml", "Dockerfile"}

SYSTEM = """אתה כותב README מקצועי בעברית לפרויקטי תוכנה.
עבוד כך: 1. הצג את רשימת הקבצים. 2. קרא את הקבצים החשובים. 3. שמור README.
מבנה: שם ותיאור, טכנולוגיות, מבנה הפרויקט, התקנה והרצה, דוגמת שימוש.
כתוב רק מה שראית בקוד, ואל תמציא. בסיום ענה במשפט אחד."""
QUESTION = "כתוב README לפרויקט הזה"


def allowed_files() -> list[str]:
    found = []
    for folder, dirs, names in os.walk(ROOT):
        # לא נכנסים לתיקיות כבדות או מוסתרות
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for name in names:
            if name in ("README_SDK.md", "README_API.md"):
                continue  # שגרסה אחת לא תעתיק מהשנייה
            if Path(name).suffix in CODE_TYPES or name in CODE_NAMES:
                found.append((Path(folder) / name).relative_to(ROOT).as_posix())
    return sorted(found)[:200]


def list_files() -> dict:
    """מחזיר את רשימת קבצי הקוד בפרויקט."""
    print("  [כלי] list_files()")
    return {"files": allowed_files()}


def read_file(path: str) -> dict:
    """קורא קובץ אחד מהפרויקט, לפי נתיב שהופיע ב-list_files."""
    print(f"  [כלי] read_file({path})")
    if path not in allowed_files():
        return {"error": "הקובץ לא קיים או לא מורשה"}
    text = (ROOT / path).read_text(encoding="utf-8", errors="replace")
    return {"content": text[:8000]}


def save_readme(content: str) -> dict:
    """שומר את ה-README המוכן בפורמט Markdown."""
    # README_SDK.md או README_API.md, לפי הקובץ שהורץ
    name = "README_SDK.md" if "sdk" in Path(sys.argv[0]).name else "README_API.md"
    print(f"  [כלי] save_readme -> {name}")
    (ROOT / name).write_text(content, encoding="utf-8")
    return {"status": "נשמר", "file": name}
