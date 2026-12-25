# סוכן כתיבת README אוטומטי (Gemini Agents)

פרויקט זה מציג מימוש של סוכן חכם (AI Agent) בשפת Python המבוסס על מודלי Gemini של Google. הסוכן סורק פרויקט תוכנה, קורא את הקבצים שלו באמצעות כלים (Function Calling), ומייצר באופן אוטומטי קובץ README מקצועי ומפורט בפורמט Markdown.

הפרויקט מספק שתי גישות מימוש עיקריות:
1. **Google GenAI SDK (`sdk_agent.py`)** – שימוש ב-SDK הרשמי של Google עם ניהול צ'אט מובנה והפעלה אוטומטית של פונקציות.
2. **REST API ישיר (`api_agent.py`)** – שימוש בקריאות HTTP ישירות מול ה-API של Gemini כולל ניהול ידני של לולאת הסוכן והכלים.

---

## טכנולוגיות
* **Python**
* **Google GenAI SDK** (`google-genai`)
* **Requests** (לקריאות API ישירות)
* **Python-Dotenv** (לטעינת משתני סביבה)
* **Truststore** (לניהול תעודות SSL)

---

## מבנה הפרויקט

```text
├── api_agent.py      # מימוש סוכן מבוסס קריאות HTTP ישירות ל-REST API של Gemini
├── sdk_agent.py      # מימוש סוכן מבוסס ה-SDK הרשמי של Google GenAI
├── readme_tools.py   # הגדרת הכלים (Tools), לוגיקת סריקת הקבצים וקריאתם
└── requirements.txt  # רשימת הספריות והתלויות של הפרויקט
```

---

## התקנה והרצה

1. **שכפול או הורדת הפרויקט** והיכנס לתיקיית הפרויקט.

2. **התקנת התלויות:**
   ```bash
   pip install -r requirements.txt
   ```

3. **הגדרת משתני סביבה:**
   צרו קובץ `.env` בתיקיית השורש והגדירו בו את המפתחות הנדרשים:
   ```env
   GEMINI_API_KEY=your_api_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```
   *(החליפו את `your_api_key_here` במפתח ה-API האמיתי שלכם מ-Google AI Studio).*

---

## דוגמת שימוש

ניתן להריץ את הסוכן באמצעות אחד משני הקבצים הקיימים:

* **הפעלה באמצעות ה-SDK הרשמי:**
  ```bash
  python sdk_agent.py
  ```
  פעולה זו תסרוק את הפרויקט ותייצר קובץ בשם `README_SDK.md`.

* **הפעלה באמצעות קריאות API ישירות:**
  ```bash
  python api_agent.py
  ```
  פעולה זו תסרוק את הפרויקט ותייצר קובץ בשם `README_API.md`.
