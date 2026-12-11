
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import ValidationError
from ollama import ResponseError
import pymupdf as pm

from models.cv import CVProfile, CVUploadResponse
from services.llm_service import analyze_cv


##importacion del servicio y modelo para la funcion de busqueda de empleo de acuerdo al cv insertado

from models.search import SearchProfile
from services.search_query_service import generate_search_profile

app = FastAPI(title="CV Reader API")


@app.get("/")
def home():
    return {
        "message": "Welcome to the CV Reader API!"
    }


@app.post("/api/cv/profile", response_model=CVProfile)
async def create_cv_profile(cv_profile: CVProfile):
    return cv_profile


@app.post("/api/cv/upload")
async def upload_cv(file: UploadFile = File(...)):

    # 1. Validar extensión del archivo
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # 2. Leer archivo PDF
    pdf_bytes = await file.read()

    # 3. Extraer texto con PyMuPDF
    try:
        with pm.open(
            stream=pdf_bytes,
            filetype="pdf"
        ) as document:

            text = ""

            for page in document:
                text += page.get_text() + "\n"

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read PDF file"
        )

    # 4. Verificar que se extrajo texto
    if not text.strip():
        raise HTTPException(
            status_code=422,
            detail="No extractable text found in PDF"
        )

    # 5. Analizar CV con el LLM
    try:
        profile = await analyze_cv(text)

    except (ResponseError, ValidationError, ValueError) as error:
        print(f"LLM error: {type(error).__name__}: {error}")
        raise HTTPException(
            status_code=502,
            detail="The LLM could not analyze the CV"
        )

    # 6. Devolver resultado estructurado
    return {
        "filename": file.filename,
        "profile": profile.model_dump()
    }


@app.post(
    "/api/search/profile",
    response_model=SearchProfile
)
async def create_search_profile(
    cv_data: CVUploadResponse
):
    try:
        search_profile = await generate_search_profile(
            cv_data.profile
        )

        return search_profile

    except (ResponseError, ValidationError, ValueError) as error:

        print("\n========== SEARCH PROFILE ERROR ==========")
        print(f"Error type: {type(error).__name__}")
        print(f"Error message: {error}")

        if isinstance(error, ResponseError):
            print(f"Status code: {error.status_code}")
            print(f"Ollama error: {error.error}")

        print("==========================================\n")

        raise HTTPException(
            status_code=502,
            detail="Unable to generate job search profile"
        )
