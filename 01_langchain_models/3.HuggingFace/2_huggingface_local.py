from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os

os.environ['HF_HOME'] = 'D:/huggingface_cache'

llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0", 
    task="tect_generation",
    pipeline_kwargs=dict(
        temperature=0.4, 
        max_completion_tokens=100
    )
)

model = ChatHuggingFace(llm)

result = model.invoke("How are you?")

print(result.content)