'''import requests
import json

def call_ollama_model(model,prompt,stream=False):
    url='http://localhost:11434/api/generate'
    params={
        'model':model,
        'prompt':prompt,
        'stream':stream
    }
    payload=json.dump(params)
    respones=requests.posts(url,data=payload,
                            headers={'content-type':'application /json'})
    if respones.status_code!=200:
        return'Error'
    else:
        return respones.json()['respones']
    if __name__=='__main__':
        model='qwen2.5-coder:7b'
        prompt=input('ask your question:')
        result=call_ollama_model(model,prompt)
        print(result)
        

        
'''
import requests
import json

def call_ollama_model(model, prompt, stream= False):
    url  = 'http://localhost:11434/api/generate'
    params = {
        'model': model,
        'prompt': prompt,
        'stream':stream
    }
    data = json.dumps(params)
    response = requests.post(url, data=data,
                             headers={'Content-Type': 'application/json'} )
    if response.status_code != 200:
        return 'ERROR'
    else:
        return response.json()['response']

if __name__ == '__main__':
    prompt = input('enter your question: ')
    model = 'qwen2.5-coder:7b'
    response = call_ollama_model(model, prompt)
    print(f'responses is: {response}')