# import torch
# from transformers import AutoTokenizer, AutoModelForCausalLM
# from transformers import AutoModelForCausalLM, AutoTokenizer
#
# MODEL_NAME = "trajkovnikola/MKLLM-7B"
# #MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
# #MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
#
#
# # tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
# # model = AutoModelForCausalLM.from_pretrained(
# #     MODEL_NAME,
# #     torch_dtype=torch.float16,
# #     device_map="auto"
# # )
#
# tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
#
# model = AutoModelForCausalLM.from_pretrained(
#     MODEL_NAME,
#     device_map="cpu",
#     dtype=torch.float32,
#     use_safetensors=True
# )
#
# def generate_mk_answer(question_mk, context_en):
#     prompt = f"""
# Ти си медицински асистент.
# Користи го следниот клинички контекст за да одговориш.
#
# КОНТЕКСТ:
# {context_en}
#
# ПРАШАЊЕ:
# {question_mk}
#
# ОДГОВОР (на македонски):
# """
#     inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
#     # outputs = model.generate(
#     #     **inputs,
#     #     max_new_tokens=300,
#     #     temperature=0.3,
#     #     do_sample=True
#     # )
#     with torch.no_grad():
#         outputs = model.generate(
#             **inputs,
#             max_new_tokens=256,
#             do_sample=False
#         )
#
#     return tokenizer.decode(outputs[0], skip_special_tokens=True)
# #
# # import torch
# # from transformers import AutoTokenizer, AutoModelForCausalLM
# #
# # MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
# #
# # tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
# #
# # model = AutoModelForCausalLM.from_pretrained(
# #     MODEL_NAME,
# #     device_map="cpu",
# #     dtype=torch.float32,
# #     low_cpu_mem_usage=True
# # )
# #
# # def generate_mk_answer(prompt: str) -> str:
# #     prompt = f"Одговори на македонски јазик:\n{prompt}"
# #
# #     inputs = tokenizer(prompt, return_tensors="pt")
# #
# #     with torch.no_grad():
# #         outputs = model.generate(
# #             **inputs,
# #             max_new_tokens=256,
# #             do_sample=False
# #         )
# #
# #     return tokenizer.decode(outputs[0], skip_special_tokens=True)
# #
# # import torch
# # from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
# #
# # MODEL_NAME = "trajkovnikola/MKLLM-7B"
# #
# # bnb_config = BitsAndBytesConfig(
# #     load_in_4bit=True,
# #     bnb_4bit_compute_dtype=torch.float16,
# #     bnb_4bit_use_double_quant=True,
# #     bnb_4bit_quant_type="nf4"
# # )
# #
# # tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
# #
# # model = AutoModelForCausalLM.from_pretrained(
# #     MODEL_NAME,
# #     quantization_config=bnb_config,
# #     device_map="auto"
# # )
# #
# # def generate_mk_answer(prompt: str) -> str:
# #     prompt = f"Одговори на македонски јазик:\n{prompt}"
# #
# #     inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
# #
# #     with torch.no_grad():
# #         output = model.generate(
# #             **inputs,
# #             max_new_tokens=200,
# #             temperature=0.2,
# #             do_sample=True
# #         )
# #
# #     return tokenizer.decode(output[0], skip_special_tokens=True)
# #
#
# from transformers import AutoTokenizer, AutoModelForCausalLM
# import torch
#
# #MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
#
# tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
#
# model = AutoModelForCausalLM.from_pretrained(
#     MODEL_NAME,
#     torch_dtype=torch.float32,
#     device_map="cpu"
# )
#
#
# def generate_mk_answer(prompt: str) -> str:
#     prompt = f"""
#     Ти си медицински асистент.
#     Одговори јасно, кратко и стручно.
#     Користи стандарден македонски јазик.
#     Не користи дијалект.
#
#     Прашање:
#     {prompt}
#
#     Одговор:
#     """
#
#     inputs = tokenizer(prompt, return_tensors="pt")
#
#     with torch.no_grad():
#         output = model.generate(
#             **inputs,
#             max_new_tokens=150,
#             temperature=0.3
#         )
#
#     return tokenizer.decode(output[0], skip_special_tokens=True)
#
# def health_assessment(*symptoms):
#     """
#     Едноставна едукативна проценка на симптоми.
#     Ова не претставува медицинска дијагноза.
#     """
#
#     symptoms = [s.lower() for s in symptoms]
#
#     if "high_blood_pressure" in symptoms or "hypertension" in symptoms:
#         return (
#             "Хипертензија (покачен крвен притисок) е состојба при која "
#             "крвниот притисок во артериите е хронично зголемен. "
#             "Доколку не се контролира, може да доведе до срцеви и "
#             "васкуларни компликации. Се препорачува консултација со лекар."
#         )
#
#     elif "headache" in symptoms and "dizziness" in symptoms:
#         return (
#             "Комбинацијата од главоболка и вртоглавица може да укажува "
#             "на замор, дехидрација или покачен крвен притисок. "
#             "Следете ги симптомите и доколку продолжат, обратете се кај лекар."
#         )
#
#     else:
#         return (
#             "Нема доволно информации за прецизна проценка. "
#             "Доколку симптомите се сериозни или траат подолго време, "
#             "се препорачува медицинска консултација."
#         )


import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

#MODEL_NAME = "trajkovnikola/MKLLM-7B"
MODEL_NAME = "finki-ukim/VezilkaLLM"

# --- Load tokenizer & model (CPU SAFE) ---
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    device_map="cpu",
    dtype=torch.float32,
    use_safetensors=True
)

# --- Load notes from file ---
def load_notes():
    with open("data/notes.txt", "r", encoding="utf-8") as f:
        return f.read()


# --- Main generation function ---
def generate_mk_answer(question_mk: str) -> str:
    context_en = load_notes()

    prompt = f"""
You are a medical assistant.
Use ONLY the information from the text below.
The text is written in English.
Answer in STANDARD MACEDONIAN language.
Be clear, short and professional.
Do NOT invent information.

TEXT:
{context_en}

QUESTION:
{question_mk}

ANSWER (in Macedonian):
"""

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=256,
            do_sample=False
        )

    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # optional cleanup (remove prompt echo)
    if "ANSWER" in answer:
        answer = answer.split("ANSWER")[-1].strip()

    return answer
