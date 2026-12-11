from agent.llm_brain import chat_with_llama

print("STUDYMATE CHAT")

while True:

    message = input("\nYou: ")

    if message.lower() == "exit":
        break

    answer = chat_with_llama(message)

    print("\nStudyMate:", answer)