from typing import TypedDict


class ResearchState(TypedDict):
    topic: str
    research: str
    draft: str
    review: str
    final_answer: str
