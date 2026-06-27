from agents.gemini_agent import GeminiAgent


def main():

    gemini = GeminiAgent()

    answer = gemini.ask(
        "Reply with exactly: Hello from GeminiAgent"
    )

    print()

    print("=" * 50)

    print(answer)

    print("=" * 50)


if __name__ == "__main__":
    main()