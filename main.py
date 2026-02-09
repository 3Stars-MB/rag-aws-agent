from agent.agent import create_agent

def main():
  agent = create_agent()

  print("AWS RAG Agent started.")
  print("Type 'exit' to quit.\n")

  while True:
    try:
      user_input = input(">>> ").strip()

      if user_input.lower() == "exit":
        print("Exiting agent. Bye!")
        break

      if not user_input:
        continue

      response = agent(user_input)
      print(response)

    except KeyboardInterrupt:
      print("\nInterrupted. Exiting agent.")
      break

    except Exception as e:
      print(f"\n[ERROR] {e}\n")

if __name__ == "__main__":
  main()