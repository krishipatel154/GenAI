import tiktoken

text = "Hello, how are you?"
tokenizer = tiktoken.encoding_for_model(model_name="gpt-4")
tokenIds = tokenizer.encode(text)

print(tokenIds)