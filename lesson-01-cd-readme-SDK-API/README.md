\# סוכן שכותב README: SDK מול API



אותו סוכן בשתי גרסאות. הוא סורק פרויקט, קורא את הקבצים ושומר README.



\- `readme\_tools.py`: הכלים, משותפים לשתי הגרסאות

\- `sdk\_agent.py`: גרסת SDK, שומרת `README\_SDK.md`

\- `api\_agent.py`: גרסת API, שומרת `README\_API.md`



\## הרצה

דרוש Python 3.10 ומעלה, וקובץ `.env` עם `GEMINI\_API\_KEY` ו-`GEMINI\_MODEL`.



&nbsp;   pip install -r requirements.txt

&nbsp;   python sdk\_agent.py .

&nbsp;   python api\_agent.py .



\## ההבדלים

| | SDK | API |

|---|---|---|

| תיאור הכלים | נבנה מהפונקציה | JSON ידני |

| לולאת הסוכן | אוטומטית | כתובה בקוד |

| היסטוריה | נשמרת ב-`chat` | נשמרת ב-`contents` |

| שליטה | חלקית | מלאה |



\## מסקנה

שתי הגרסאות פונות לאותו API. ב-SDK הספרייה מנהלת את הלולאה,

וב-API אני מנהלת אותה. סוכן הוא בעצם לולאה של בקשות HTTP.



