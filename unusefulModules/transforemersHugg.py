from transformers import pipeline

# Initialize the pipeline
pipe = pipeline("text2text-generation", model="google/flan-t5-large")

prompt = "What is happiness"

# Generate longer output
result = pipe(
    prompt,
    max_length=200,               # Maximum length of the response
    min_length=100,               # Minimum length of the response
    temperature=1.0,              # Controls creativity (higher = more creative)
    num_return_sequences=1,       # Number of outputs to return
    early_stopping=False          # Ensures generation continues until max_length
)

# Extract and print the output
output = result[0]["generated_text"]
print(output)