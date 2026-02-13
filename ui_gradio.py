# import gradio as gr
# from chat_backend import chat_fn
#
# with gr.Blocks(title="MK Медицински Асистент") as demo:
#
#     gr.Markdown(
#         """
#         # 🩺 Македонски Медицински Асистент
#         **Истражувачки чет-асистент базиран на MIMIC-III и MKLLM-7B**
#         """
#     )
#
#     chatbot = gr.Chatbot(
#         height=400,
#         label="Разговор"
#     )
#
#     msg = gr.Textbox(
#         placeholder="Постави прашање на македонски",
#         label="Прашање"
#     )
#
#     clear = gr.Button("Исчисти разговор")
#
#     def respond(message, chat_history):
#         bot_message = chat_fn(message, chat_history)
#         chat_history.append((message, bot_message))
#         return "", chat_history
#
#     msg.submit(respond, [msg, chatbot], [msg, chatbot])
#     clear.click(lambda: [], None, chatbot)
#
# demo.launch()
# #
# # import gradio as gr
# # from langgraph_flow import app
# #
# # css = """
# # body {
# #     background: linear-gradient(135deg, #fafaff, #ddd6fe, #bfdbfe);
# #     color: #111;
# # }
# #
# # .gradio-container {
# #     background: transparent !important;
# # }
# #
# # #chat-container {
# #     background: rgba(255, 255, 255, 0.75);
# #     border-radius: 16px;
# #     padding: 20px;
# #     box-shadow: 0 20px 40px rgba(0,0,0,0.08);
# # }
# # """
# #
# # def chat_fn(message, history):
# #     result = app.invoke({"question": message})
# #     return result["answer"]
# #
# # with gr.Blocks(css=css) as demo:
# #     gr.Markdown(
# #         """
# #         <div style="text-align:center;">
# #             <h1>Македонски медицински асистент</h1>
# #             <p>LangGraph · RAG · MKLLM</p>
# #         </div>
# #         """
# #     )
# #
# #     with gr.Column(elem_id="chat-container"):
# #         chatbot = gr.Chatbot(height=420)
# #         msg = gr.Textbox(
# #             placeholder="Постави медицинско прашање",
# #             show_label=False
# #         )
# #
# #     msg.submit(
# #         lambda m, h: ("", h + [(m, chat_fn(m, h))]),
# #         [msg, chatbot],
# #         [msg, chatbot]
# #     )
# #
# # demo.launch()
#

import gradio as gr
from chat_backend import chat_fn

def respond(message, history):
    return chat_fn(message, history)

gr.ChatInterface(
    fn=respond,
    title="Медицински асистент (MK)",
    description="LangGraph + RAG + Македонски јазик",
    theme=gr.themes.Soft()
).launch()
