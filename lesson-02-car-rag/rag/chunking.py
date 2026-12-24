"""Splits documents into chunks. Each chunk keeps its own text and a copy of the document's metadata."""
from dataclasses import dataclass

from rag.loader import Doc


@dataclass
class Chunk:
    id: str            # "<doc id>#<number>", e.g. "of-210-city#2"
    doc_id: str
    text: str          # the original text, exactly as it will be shown to the model
    meta: dict


def chunk_fixed(doc: Doc, size: int = 350, overlap: int = 50) -> list[Chunk]:
    """Baseline: cut every `size` characters, with `overlap` characters repeated between neighbours."""
    chunks = []
    step = size - overlap
    for start in range(0, max(len(doc.text), 1), step):
        piece = doc.text[start:start + size]
        if piece.strip():
            chunks.append(Chunk(f"{doc.id}#{len(chunks)}", doc.id, piece, dict(doc.meta)))
        if start + size >= len(doc.text):
            break
    return chunks

def chunk_by_headings(doc: Doc) -> list[Chunk]:
    sections = []                          # כאן נאסוף את כל הסעיפים: זוגות של (כותרת, שורות)
    heading, lines = None, []              # הסעיף הנוכחי: עוד אין כותרת, ואין שורות

    for line in doc.text.splitlines():     # עוברים על המסמך שורה אחרי שורה
        if line.startswith("# "):          # שורת הכותרת הראשית של המסמך
            continue                       # מדלגים עליה, השם כבר נמצא ב־doc.title
        if line.startswith("## "):         # התחלה של סעיף חדש
            sections.append((heading, lines))      # סוגרים את הסעיף הקודם ושומרים אותו
            heading, lines = line[3:].strip(), []  # פותחים סעיף חדש: הכותרת בלי "## "
        else:
            lines.append(line)             # שורה רגילה מצטרפת לסעיף הנוכחי
    sections.append((heading, lines))      # שומרים גם את הסעיף האחרון

    chunks = []                            # כאן ייאספו הקטעים הסופיים
    for heading, lines in sections:        # עוברים על כל סעיף
        body = "\n".join(lines).strip()    # מחברים את השורות לטקסט אחד, בלי רווחים בקצוות
        if not body:                       # סעיף ריק (למשל לפני ה־## הראשון אין טקסט)
            continue                       # לא יוצרים ממנו קטע
        path = f"{doc.title} › {heading}" if heading else doc.title  # שורת השם
        meta = dict(doc.meta)              # עותק של המטא־דאטה של המסמך
        meta["section"] = heading or ""    # מוסיפים לו את שם הסעיף
        chunks.append(Chunk(
            f"{doc.id}#{len(chunks)}",     # מזהה: of-210-city#0, #1, #2...
            doc.id,                        # מאיזה מסמך הקטע
            f"{path}\n\n{body}",           # הטקסט: שורת השם, שורה ריקה, ואז הסעיף
            meta,                          # המטא־דאטה
        ))
    return chunks                          # מחזירים את רשימת הקטעים