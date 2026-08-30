from graph import build_graph


def main():
    app = build_graph()
    topic = input("Enter a topic: ")
    result = app.invoke({
        "topic": topic,
        "research": "",
        "draft": "",
        "review": "",
        "final_answer": "",
    })
    print("\n=== FINAL ANSWER ===\n")
    print(result["final_answer"])


if __name__ == "__main__":
    main()
