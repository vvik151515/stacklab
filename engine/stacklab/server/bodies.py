"""Request bodies that more than one router reads. The others stand next to their route."""

from __future__ import annotations

from pydantic import BaseModel, Field

MAX_CODE = 50_000


class CodeIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    data: str | None = Field(default=None, max_length=500)  # the example's data= parameter
    stdin: str = Field(default="", max_length=10_000)
