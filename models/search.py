
from pydantic import BaseModel, Field


class TargetRole(BaseModel):

    title: str = Field(
        ...,
        description="Professional job title"
    )

    seniority: str = Field(
        ...,
        description="Recommended experience level"
    )

    reason: str = Field(
        ...,
        description="Why this role matches the CV"
    )


class SearchQueries(BaseModel):

    jobs: list[str] = Field(
        ...,
        description="Search queries for formal job listings"
    )

    recruiter_posts: list[str] = Field(
        ...,
        description="Search queries for recruiter publications"
    )


class SearchProfile(BaseModel):

    professional_summary: str = Field(
        ...,
        description="Summary of the candidate's professional profile"
    )

    target_roles: list[TargetRole] = Field(
        ...,
        description="Recommended professional roles"
    )

    primary_skills: list[str] = Field(
        ...,
        description="Main professional and technical skills"
    )

    secondary_skills: list[str] = Field(
        ...,
        description="Complementary professional skills"
    )

    industries: list[str] = Field(
        ...,
        description="Potential industries for the candidate"
    )

    search_queries: SearchQueries
