# אוטומציית יצירת קבצי README בעזרת סוכני AI (Gemini)

פרויקט זה מציג מימוש של סוכני בינה מלאכותית (AI Agents) המשתמשים במודל **Gemini** כדי לסרוק אוטומטית פרויקט תוכנה, לנתח את קובצי הקוד שלו, ולייצר עבורו קובץ תיעוד (`README`) מקצועי ומפורט בפורמט Markdown בעברית.

---

## טכנולוגיות

* **Python**
* **Google Gemini API** (דרך חבילת הרשמיות ו-REST API)
* **google-genai** / **requests**
* **python-dotenv**
* **truststore**

---

## מבנה הפרויקט

```text
├── api_agent.py      # מימוש סוכן העובד מול Gemini API באופן ישיר באמצעות קריאות HTTP
├── sdk_agent.py      # מימוש סוכן העובד מול Gemini API באמצעות Google GenAI SDK הרשמי
├── readme_tools.py   # ספריית כלים משותפת (כלים לסריקת קבצים, קריאת קבצים ושמירת ה-README)
└── requirements.txt  # רשימת התלויות והספריות החיצוניות של הפרויקט
```

---

## התקנה והרצה

1. **התקנת התלויות:**
   ודא שמותקנת פייתון במחשב, והתקן את הספריות מתוך קובץ ה-`requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

2. **הגדרת משתני סביבה:**
   צור קובץ `.env` בתיקיית השורש והגדר בו את המפתחות הנדרשים:
   ```env
   GEMINI_API_KEY=your_api_key_here
   GEMINI_MODEL=gemini-2.5-flash (או מודל מתאים אחר)
   ```

3. **הרצת הסוכנים:**
   * הרצת הסוכן המשתמש ב-SDK הרשמי (ישמור קובץ בשם `README_SDK.md`):
     ```bash
     python sdk_agent.py
     ```
   * הרצת הסוכן המשתמש ב-API הישיר (ישמור קובץ בשם `README_API.md`):
     ```bash
     python api_agent.py
     ```

---

## דוגמת שימוש

הפרויקט מופעל משורת הפקודה. הסוכן מריץ לולאה שבה הוא קורא לכלי `list_files` כדי לגלות את מבנה הפרויקט, קורא קבצים נבחרים בעזרת `read_file` ולבסוף מפיק את התיעוד ושומר אותו באמצעות `save_readme`.
