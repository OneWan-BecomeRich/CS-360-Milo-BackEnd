from huggingface_hub import InferenceClient
import os

api_key=os.getenv("api_key_token")

client = InferenceClient(api_key)
message="What is happiness. GGive me a short answer"
modelUsed="codellama/CodeLlama-34b-Instruct-hf"


messages = [
	{ "role": "user", "content":message}
]

#model="meta-llama/Llama-3.1-8B-Instruct"
stream = client.chat.completions.create(
    model=modelUsed, 
	messages=messages, 
	temperature=0.5,
	max_tokens=200,
	top_p=0.7,
	stream=True
)

response=""
for chunk in stream:
    response+=chunk.choices[0].delta.content

response=" ".join(response.split())

print(response)