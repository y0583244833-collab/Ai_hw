<div align="center" dir="rtl">

# 📝 README Agent

### סוכן AI אחד, שני מימושים: SDK מול API

<span dir="ltr">🐍 Python 3.10+ &nbsp;•&nbsp; 🧠 Gemini &nbsp;•&nbsp; 🟢 SDK &nbsp;•&nbsp; 🔴 API</span>

</div>

<div dir="rtl">

## 🎯 על הפרויקט

הסוכן מקבל תיקיית פרויקט, **מחליט בעצמו** אילו קבצים לקרוא, וכותב עבורה README מקצועי.

בניתי אותו פעמיים, עם אותו מודל, אותן הוראות ואותם כלים. ההבדל היחיד הוא **מי מנהל את לולאת הסוכן**: הספרייה או הקוד שלי.

> 💡 **הרעיון המרכזי:** SDK אינו תחליף ל-API. הוא ספרייה שעוטפת אותו. שתי הגרסאות פונות לאותו שירות.

## 🧠 איך הסוכן עובד

המודל לא מריץ קוד. הוא רק **מבקש** להפעיל כלי, והתוכנית מריצה אותו ומחזירה את התוצאה.

</div>

```mermaid
flowchart LR
    Q([📁 תיקיית פרויקט]) --> M{{🧠 Gemini}}
    M -->|מבקש כלי| T[🔧 הרצת הכלי]
    T -->|תוצאה| M
    M -->|אין עוד בקשות| R([✅ README מוכן])

    style Q fill:#4285F4,stroke:#1a56b0,color:#fff
    style M fill:#8E75B2,stroke:#5e4a7d,color:#fff
    style T fill:#F9AB00,stroke:#b37b00,color:#000
    style R fill:#34A853,stroke:#1e7a37,color:#fff
```

<div dir="rtl">

| 🔧 כלי | מה הוא עושה |
|---|---|
| `list_files` | מחזיר את רשימת קובצי הקוד בפרויקט |
| `read_file` | קורא קובץ אחד מהרשימה |
| `save_readme` | שומר את ה-README המוכן |

## ⚖️ SDK מול API

| | 🟢 SDK | 🔴 API |
|---|---|---|
| **קובץ** | `sdk_agent.py` | `api_agent.py` |
| **שורות קוד** (בלי ריקות) | 22 | 67 |
| **תיאור הכלים** | נבנה אוטומטית מהפונקציה | JSON שנכתב ידנית |
| **לולאת הסוכן** | מוסתרת בתוך הספרייה | לולאת `for` בקוד שלי |
| **היסטוריית השיחה** | נשמרת באובייקט `chat` | נשמרת ברשימה `contents` |
| **שגיאות** | חריגה מוכנה, כמו `ServerError` | בדיקה ידנית של קוד התשובה |
| **שליטה בכל צעד** | חלקית | מלאה |
| **מתי לבחור** | פיתוח מהיר, רוב הפרויקטים | אין SDK לשפה, או שנדרשת שליטה מלאה |

### אותה פעולה, בשני סגנונות

**🟢 SDK:** שורה אחת מפעילה את כל הסיבובים.

</div>

```python
chat.send_message(question)
```

<div dir="rtl">

**🔴 API:** כל סיבוב מנוהל בקוד (גרסה מקוצרת).

</div>

```python
for step in range(1, 31):
    message = call_model(contents)      # one HTTP request
    contents.append(message)            # keep the history
    calls = [p["functionCall"] for p in message["parts"] if "functionCall" in p]
    if not calls:
        return "".join(p.get("text", "") for p in message["parts"])
    # run the tools, then append their results to contents
```

<div dir="rtl">

## 🔍 מה קורה בהרצה אמיתית

בהרצת גרסת ה-API על הפרויקט הזה עצמו נשלחו **4 בקשות HTTP** והופעלו **6 כלים**:

| סיבוב | מה המודל ביקש |
|:---:|---|
| 1️⃣ | את רשימת הקבצים |
| 2️⃣ | לקרוא 4 קבצים בבת אחת |
| 3️⃣ | לשמור את ה-README |
| 4️⃣ | שום כלי, ולכן זו התשובה הסופית |

גרסת ה-SDK הפעילה את אותם 6 כלים באותו סדר, אבל הסיבובים עצמם מוסתרים בתוך הספרייה.

## 🚀 התקנה והרצה

**1. התקנת הספריות**

</div>

```bash
pip install -r requirements.txt
```

<div dir="rtl">

**2. יצירת קובץ <code dir="ltr">.env</code>** עם מפתח מ-[Google AI Studio](https://aistudio.google.com/apikey)

</div>

```env
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

<div dir="rtl">

**3. הרצה** (הנקודה מציינת את התיקייה הנוכחית, ואפשר לתת נתיב לכל פרויקט אחר)

</div>

```bash
python sdk_agent.py .
python api_agent.py .
```

<div dir="rtl">

## 📂 מבנה הפרויקט

| קובץ | תפקיד |
|---|---|
| `readme_tools.py` | הכלים וההוראות, משותפים לשתי הגרסאות |
| `sdk_agent.py` | 🟢 הסוכן בגרסת SDK |
| `api_agent.py` | 🔴 הסוכן בגרסת API |
| `README_SDK.md` | דוגמת פלט של גרסת ה-SDK |
| `README_API.md` | דוגמת פלט של גרסת ה-API |

## 🔐 אבטחה

- **קריאה מוגבלת:** הסוכן קורא רק קבצים שמופיעים ברשימה המותרת, ולא יכול לצאת מתיקיית הפרויקט.
- **סודות מוגנים:** <code dir="ltr">.env</code> לא נסרק, לא נשלח למודל ולא עולה ל-Git.
- **עצירה בטוחה:** מספר הסיבובים מוגבל, כדי למנוע לולאה אינסופית.

> ⚠️ תוכן הקבצים שהסוכן קורא נשלח ל-Gemini, ולכן אין להריץ אותו על קוד שמכיל סיסמאות.

## 🎓 מסקנה

סוכן הוא בעצם **לולאה של בקשות HTTP** סביב מודל שיודע לבקש כלים.

ה-SDK נתן לי **מהירות ופשטות**, וה-API נתן לי **שליטה והבנה** של מה שקורה מתחת.

</div>
