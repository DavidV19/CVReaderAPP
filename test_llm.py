
import asyncio

from services.llm_service import analyze_cv


async def main():

    cv_text = """
    David Veloz
    david@example.com

    EDUCATION
    Software Engineering
    Universidad Ejemplo
    Graduated in 2024

    EXPERIENCE
    Backend Developer at Tech Company
    Worked for 2 years developing REST APIs.

    SKILLS
    Python, FastAPI, PostgreSQL, Docker

    LANGUAGES
    Spanish and English
    """

    profile = await analyze_cv(cv_text)

    print(profile.model_dump_json(indent=4))


if __name__ == "__main__":
    asyncio.run(main())
