from langgraph.graph import StateGraph, START, END

from agents import research_agent, writer_agent, reviewer_agent, finalizer_agent
from state import ResearchState


def build_graph():
    graph = StateGraph(ResearchState)

    graph.add_node("researcher", research_agent)
    graph.add_node("writer", writer_agent)
    graph.add_node("reviewer", reviewer_agent)
    graph.add_node("finalizer", finalizer_agent)

    graph.add_edge(START, "researcher")
    graph.add_edge("researcher", "writer")
    graph.add_edge("writer", "reviewer")
    graph.add_edge("reviewer", "finalizer")
    graph.add_edge("finalizer", END)

    return graph.compile()
