# from typing import TypedDict
# from langgraph.graph import StateGraph, END
#
# from translate import mk_to_en
# from rag import retrieve_en
# from llm import generate_mk_answer
#
# class GraphState(TypedDict):
#     question_mk: str
#     question_en: str
#     context_en: str
#     answer_mk: str
#
# # Nodes
# def node_translate(state: GraphState):
#     return {"question_en": mk_to_en(state["question_mk"])}
#
#
# def node_retrieve(state: GraphState):
#     ctx = retrieve_en(state["question_en"])
#     return {"context_en": "\n\n".join(ctx)}
#
# #Graph
# def node_generate(state: GraphState):
#     answer = generate_mk_answer(
#         state["question_mk"],
#         state["context_en"]
#     )
#     return {"answer_mk": answer}
#
#
# graph = StateGraph(GraphState)
#
# graph.add_node("translate", node_translate)
# graph.add_node("retrieve", node_retrieve)
# graph.add_node("generate", node_generate)
#
# graph.set_entry_point("translate")
# graph.add_edge("translate", "retrieve")
# graph.add_edge("retrieve", "generate")
# graph.add_edge("generate", END)
#
# app = graph.compile()

# from langgraph.graph import StateGraph, END
# from typing import TypedDict
# from llm import generate_mk_answer
#
# class ChatState(TypedDict):
#     question: str
#     answer: str
#
# def llm_node(state: ChatState) -> ChatState:
#     answer = generate_mk_answer(state["question"])
#     return {
#         "question": state["question"],
#         "answer": answer
#     }
#
# graph = StateGraph(ChatState)
#
# graph.add_node("llm", llm_node)
# graph.set_entry_point("llm")
# graph.add_edge("llm", END)
#
# app = graph.compile()

from langgraph.graph import StateGraph, END
from llm import generate_mk_answer
from typing import TypedDict

class GraphState(TypedDict):
    question: str
    answer: str

def llm_node(state: GraphState):
    answer = generate_mk_answer(state["question"])
    return {"answer": answer}

graph = StateGraph(GraphState)

graph.add_node("llm", llm_node)
graph.set_entry_point("llm")
graph.add_edge("llm", END)

app = graph.compile()
