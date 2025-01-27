# Use a pipeline as a high-level helper
from transformers import pipeline

#pipe = pipeline("text2text-generation", model="google/flan-t5-large")
pipe = pipeline("text2text-generation", model="gpt2")
result=pipe("How to make more money",max_length=2000, num_return_sequences=1)
output=result[0]["generated_text"]

print(output)