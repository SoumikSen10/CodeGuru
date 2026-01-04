import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"

headers = {
    'Content-Type' : 'application/json',
}

history = []

def generate_response(prompt) :
    global history
    
    history.append(prompt)
    # Right now, history grows forever → memory issue.
    
    history = history[-5:]  # keep last 5 messages only

    final_prompt = "\n".join(history)
    
    data = {
        "model" : "codeguru",
        "prompt" : final_prompt,
        "stream" : False,
    }
    
    response = requests.post(url, headers = headers, data = json.dumps(data))
    
    if response.status_code == 200 :
        response = response.text
        data = json.loads(response)
        actual_response = data['response']
        
        return actual_response
    else :
        print("error:",response.text)
        
# Frontend with Gradio        
interface = gr.Interface(
    fn = generate_response,
    inputs = gr.Textbox(lines = 4, placeholder = "Enter your Prompt"),
    outputs = "text"
)

interface.launch()


# Ask questions like : Provide me a java code to perform binary search.



"""
To prepare codeguru we will need codellama
# Instructions to setup locally
Open terminal and navigate to this directory.
Next run : ollama create codeguru -f modelfile
Then run : ollama run codeguru 
Turn off terminal (Setup is done)
"""