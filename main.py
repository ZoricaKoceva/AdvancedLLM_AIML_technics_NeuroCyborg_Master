from langgraph_flow import app

if __name__ == "__main__":
    print("MK Медицински Асистент\n")

    while True:
        q = input("Прашање: ")
        state = {"question_mk": q}
        result = app.invoke(state)

        print("\nОдговор:\n")
        print(result["answer_mk"])

