from transformers import pipeline

def hf_llm_backend(prompt: str) -> str:
    generator = pipeline(
        "text2text-generation",
        model="google/flan-t5-base",
        max_new_tokens=512,
        do_sample=False
    )
    return generator(prompt)[0]["generated_text"]
