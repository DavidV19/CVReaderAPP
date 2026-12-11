
from pydantic import BaseModel, Field


class Education(BaseModel):
    institution: str | None = Field(
        ...,
        description="Educational institution name"
    )
    degree: str | None = Field(
        ...,
        description="Academic degree"
    )
    graduation_year: int | None = Field(
        ...,
        description="Graduation year"
    )


class Experience(BaseModel):
    company: str | None = Field(...)
    position: str | None = Field(...)
    start_date: str | None = Field(...)
    end_date: str | None = Field(...)
    description: str | None = Field(...)

class CVProfile(BaseModel):
    name: str | None = Field(...)
    email: str | None = Field(...)
    phone: str | None = Field(...)

    education: list[Education] = Field(
        ...,
        description="All education records found in the CV"
    )
    experience: list[Experience] = Field(
        ...,
        description="All professional experiences found in the CV"
    )
    skills: list[str] = Field(
        ...,
        description="Technical and professional skills"
    )
    languages: list[str] = Field(
        ...,
        description="Languages and proficiency levels"
    )
class CVUploadResponse(BaseModel):
    filename: str
    profile: CVProfile