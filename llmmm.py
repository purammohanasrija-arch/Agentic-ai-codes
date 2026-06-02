import ollama
convo = []

def stream_response(prompt):
    convo.append({'role': 'user', 'content': prompt})
    response = ''
    # stream = ollama.chat(model='llama3.1:8b', messages=convo, stream=True)
    stream = ollama.chat(model='llama3.2',   messages=convo, stream=True)
    # stream = ollama.chat(model='Ai-Avathar2.0', messages=convo, stream=True)
    for chunk in stream:
        response += chunk['message']['content']
        print(chunk['message']['content'], end='', flush=True)
    convo.append({'role': 'assistant', 'content': response})
    return response

# prompt = 'Total Income: 20000\n' \
# 'Expenses: 10000' \
# '\nTotal Expenses: 14000. Give me plan' \
# ' to reduce expenses ' \
# 'on entertainment and bills'
prompt = 'what is Flask APi.?'
response = stream_response(prompt=prompt)