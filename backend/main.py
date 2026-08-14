from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

notes_text = ""


@app.get("/")
def home():
    return {"message": "AskMyNotes backend is running"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    global notes_text

    content = await file.read()

    if file.filename.lower().endswith(".pdf"):
        pdf = PdfReader(io.BytesIO(content))

        text = ""

        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        notes_text = text

    else:
        notes_text = content.decode("utf-8", errors="ignore")

    return {
        "message": "File uploaded successfully",
        "filename": file.filename
    }


@app.post("/ask")
async def ask_question(data: dict):
    question = data.get("question", "").lower()

    if not notes_text:
        return {
            "answer": "Please upload your notes first."
        }

    sentences = notes_text.replace("\n", " ").split(".")

    matching_sentences = []

    for sentence in sentences:
        if any(word in sentence.lower() for word in question.split()):
            matching_sentences.append(sentence.strip())

    if matching_sentences:
        answer = ". ".join(matching_sentences[:3])
    else:
        answer = "I couldn't find an answer in your uploaded notes."

    return {
        "answer": answer
    }