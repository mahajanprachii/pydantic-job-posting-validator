
from pydantic import (
    BaseModel,
    HttpUrl,
    Field,
    ValidationError,
    field_validator,
    model_validator
)


class JobPosting(BaseModel):

    title: str
    company: str
    url: HttpUrl
    salary_lpa: float | None = Field(default=None, ge=0)
    remote: bool = False
    location: str | None = None

    # TODO 2.2: Clean the job title
    @field_validator("title")
    @classmethod
    def clean_title(cls, v):

        v = " ".join(v.split())

        if not v:
            raise ValueError("title can't be empty")

        return v

    # TODO 2.3: Validate location
    @model_validator(mode="after")
    def validate_location(self):

        if not self.remote and not self.location:
            raise ValueError("location is required for on-site jobs")

        return self


# TODO 2.4: Validate all job postings
def parse_postings(
    raw: list[dict]
) -> tuple[list[JobPosting], list[str]]:

    valid_postings = []
    errors = []

    for index, record in enumerate(raw):

        try:
            posting = JobPosting(**record)
            valid_postings.append(posting)

        except ValidationError as e:

            error = e.errors()[0]

            field = error["loc"][0] if error["loc"] else "posting"
            message = error["msg"]

            errors.append(
                f"record {index}: {field}: {message}"
            )

    return valid_postings, errors
