from transformers import MarianMTModel, MarianTokenizer
import torch

mk_en_model = "Helsinki-NLP/opus-mt-mk-en"

mk_en_tokenizer = MarianTokenizer.from_pretrained(mk_en_model)

mk_en_translator = MarianMTModel.from_pretrained(
    mk_en_model,
    torch_dtype=torch.float32,
    use_safetensors=True
)

def mk_to_en(text: str) -> str:
    inputs = mk_en_tokenizer(text, return_tensors="pt", padding=True)
    with torch.no_grad():
        translated = mk_en_translator.generate(**inputs)
    return mk_en_tokenizer.decode(translated[0], skip_special_tokens=True)
