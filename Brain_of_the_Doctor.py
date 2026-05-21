#Step1: Setup GROQ API key
import os

from groq import Groq
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

#Step2: Convert image to required format
import base64  #bits to string encoding and decoding library so that the information does not get currupted during transmission

#open the image file in binary mode
def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(image_file.read()).decode("utf-8")
    return encoded_image


#Step3: Setup Multimodal LLM 

model = "meta-llama/llama-4-scout-17b-16e-instruct"

def analyse_image_with_query(model, query, encoded_image):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text", 
                    "text": query
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{encoded_image}",
                    },
                },
            ],
        }]

    chat_completion = client.chat.completions.create( #create a chat completion using the GROQ client
        model=model,
        messages=messages,
    )
    
    return (chat_completion.choices[0].message) #return the response from the model