from langchain_ollama import ChatOllama

from state import ResearchState

MODEL = ChatOllama(model="qwen3.5:4b", temperature=0)


def research_agent(state: ResearchState) -> dict:
    response = MODEL.invoke([
        {
            "role": "system",
            "content": (
                "You are a technical researcher. Analyze the given "
                "topic and provide accurate technical information."
            ),
        },
        {"role": "user", "content": state["topic"]},
    ])
    return {"research": response.content}


def writer_agent(state: ResearchState) -> dict:
    response = MODEL.invoke([
        {
            "role": "system",
            "content": (
                "You are a technical writer. Write a clear and "
                "beginner-friendly explanation using the provided research."
            ),
        },
        {
            "role": "user",
            "content": f"Topic:\n{state['topic']}\n\nResearch:\n{state['research']}",
        },
    ])
    return {"draft": response.content}


def reviewer_agent(state: ResearchState) -> dict:
    response = MODEL.invoke([
        {
            "role": "system",
            "content": (
                "You are a strict technical reviewer. Analyze the draft "
                "for incorrect information, missing details, unclear "
                "explanations, and technical problems."
            ),
        },
        {
            "role": "user",
            "content": f"Topic:\n{state['topic']}\n\nDraft:\n{state['draft']}",
        },
    ])
    return {"review": response.content}


def finalizer_agent(state: ResearchState) -> dict:
    response = MODEL.invoke([
        {
            "role": "system",
            "content": (
                "You are a senior technical editor. Produce the final "
                "answer using the draft and reviewer feedback. Correct "
                "problems where necessary and keep the explanation clear."
            ),
        },
        {
            "role": "user",
            "content": (
                f"Topic:\n{state['topic']}\n\n"
                f"Draft:\n{state['draft']}\n\n"
                f"Review:\n{state['review']}"
            ),
        },
    ])
    return {"final_answer": response.content}
