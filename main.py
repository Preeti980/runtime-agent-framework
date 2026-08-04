from app.orchestrator import AgentOrchestrator


def main():

    print("=" * 60)
    print(" Runtime Agent Folder Creator ")
    print("=" * 60)

    n = int(input("Enter number of folders (N): "))
    m = int(input("Enter number of files per folder (M): "))

    orchestrator = AgentOrchestrator(n, m)

    orchestrator.start()

    print("\nCompleted Successfully!")


if __name__ == "__main__":
    main()