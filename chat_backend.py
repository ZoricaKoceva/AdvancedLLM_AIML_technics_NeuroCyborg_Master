# from langgraph_flow import app
#
# def chat_fn(message, history):
#     """
#     message: тековно прашање (MK)
#     history: листа од (user, assistant) – може да се игнорира или користи
#     """
#     state = {"question_mk": message}
#     result = app.invoke(state)
#
#     answer = result["answer_mk"]
#     return answer

from langgraph_flow import app

def chat_fn(message, history):
    state = {
        "question": message
    }
    result = app.invoke(state)
    return result["answer"]
