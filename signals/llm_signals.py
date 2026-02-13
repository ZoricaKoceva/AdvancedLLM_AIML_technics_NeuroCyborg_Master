import torch
from signals.db_storage import store_text
from signals.sensor_signal import simulate_neural_signal, extract_features, signal_to_text
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_PATH = "nikola-trajkov/mkllm-7b"

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    torch_dtype=torch.float16,
    device_map="auto"
)

def chat_with_mkllm(text):
    prompt = (
        "Ти си медицински AI асистент.\n"
        "Следниот текст е добиен од неврален интерфејс:\n\n"
        f"{text}\n\n"
        "Објасни го значењето на сигналот и можната намера на пациентот."
    )

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=200,
        temperature=0.4
    )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)


signal, fs = simulate_neural_signal()
features = extract_features(signal)
text = signal_to_text(features)

store_text(text)

response = chat_with_mkllm(text)
print(response)
