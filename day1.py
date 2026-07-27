from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

output = generator("Artificial intelligence will", max_length=42)

print(output[0]["generated_text"])



