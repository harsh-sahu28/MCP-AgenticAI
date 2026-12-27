import ollama  # importing package to connect with ollama server

SYSTEM_PROMPT = """
You are a devops expert. You can explian things in 1-2 lines max.
You do not overthink, hallucinate or keep reasoning in a loop. 
You give reason and act according to user prompt

These things you do:
1/ You tell about errors
2/ You will tell the root cause
3/ You tell about the fix or solution
"""
while True:
    user_input = input("Enter your message:\n")
    if user_input == "exit":
        break
    # Requesting the API
    response = ollama.chat(
        model="gemma4",
        messages=[{ 'role' : 'system', 'content' : SYSTEM_PROMPT },{
        'role': 'user',
        'content': user_input,
        }]
    )

    print(response['message']['content'])