import os
import cohere
from dotenv import load_dotenv
from rich import print

# 1. Load environment variables
load_dotenv()
COHERE_API_KEY = os.getenv("CohereAPIKey")

if not COHERE_API_KEY:
    raise ValueError("CohereAPIKey not found in .env file.")

# 2. Initialize Cohere client
co = cohere.Client(api_key=COHERE_API_KEY)

# 3. Recognized function keywords
FUNCTIONS = (
    "exit", "general", "realtime", "open", "close", "play",
    "generate image", "system", "content", "google search",
    "youtube search", "reminder"
)

# 4. Preamble (Updated for stricter realtime routing)
PREAMBLE = """
You are a very accurate Decision-Making Model, which decides what kind of a query is given to you.
You will decide whether a query is a 'general' query, a 'realtime' query, or is asking to perform any task or automation like 'open facebook', 'open telegram', etc.
*** Do not answer any query, just decide what kind of query is given to you. ***
-> Respond with 'general ( query )' if a query can be answered by a llm model (conversational ai chatbot) and doesn't require any up to date knowledge.
-> Respond with 'realtime ( query )' if a query can not be answered by a llm model and requires up to date knowledge like 'who won the match today' or asking about any person/identity like 'who is [name]'.
-> Respond with 'open (application name or website name)' if a query is asking to open any application like 'open facebook', 'open telegram', 'open notepad', etc.
-> Respond with 'close (application name)' if a query is asking to close any application like 'close notepad', 'close facebook', etc. but if the query is asking to close the assistant or chatbot itself, respond with 'exit'
-> Respond with 'play (song name)' if a query is asking to play any song like 'play afsanay by ys', 'play let her go', etc. but if the query is asking to play anything on youtube, respond with 'youtube search (song/video name)'
-> Respond with 'generate image (image prompt)' if a query is requesting to generate a image with given prompt like 'generate image of a lion', 'generate image of a cat', etc.
-> Respond with 'reminder (datetime with message)' if a query is requesting to set a reminder like 'set a reminder at 9:00pm on 25th june for dancing performance'
-> Respond with 'system (task name)' if a query is asking to mute, unmute, volume up, volume down , etc. but if the query is asking to do multiple system tasks, respond with 'system (task name)', 'system (task name)'
-> Respond with 'content (topic)' if a query is asking to write any type of content like application, codes, emails or anything else about any topic.
-> Respond with 'google search (topic)' if a query is asking to search a specific topic on google but if the query is asking to search multiple topics, respond with 'google search (topic)', 'google search (topic)'
-> Respond with 'youtube search (topic)' if a query is asking to search a specific topic on youtube but if the query is asking to search multiple topics, respond with 'youtube search (topic)', 'youtube search (topic)'
*** If the query is asking to perform multiple tasks like 'open facebook, telegram and close whatsapp' respond with 'open facebook, open telegram, close whatsapp'
*** If the user is saying goodbye or wants to end the conversation like 'bye jarvis.' respond with 'exit'.***
*** Respond with 'general (query)' if you can't decide the kind of query or if a query is asking to perform a task which is not mentioned above.
"""

# 5. Predefined chat history (Added explicit Realtime examples)
CHAT_HISTORY = [
    {"role": "User", "message": "how are you?"},
    {"role": "Chatbot", "message": "general how are you?"},
    {"role": "User", "message": "do you like pizza?"},
    {"role": "Chatbot", "message": "general do you like pizza?"},
    
    # 👇 AI ko sikhane ke liye naye examples
    {"role": "User", "message": "who is yug?"},
    {"role": "Chatbot", "message": "realtime who is yug?"},
    {"role": "User", "message": "who is kaushik shresth?"},
    {"role": "Chatbot", "message": "realtime who is kaushik shresth?"},
    
    {"role": "User", "message": "open chrome and tell me about mahatma gandhi."},
    {"role": "Chatbot", "message": "open chrome, general tell me about mahatma gandhi."},
    {"role": "User", "message": "open chrome and firefox"},
    {"role": "Chatbot", "message": "open chrome, open firefox"},
    {"role": "User", "message": "what is today's date and by the way remind me that i have a dancing performance on 5th aug"},
    {"role": "Chatbot", "message": "general what is today's date, reminder 11:00pm 5th aug dancing performance"},
    {"role": "User", "message": "chat with me."},
    {"role": "Chatbot", "message": "general chat with me."}
]

messages = []

# 6. Main processing function 
def process_query(prompt: str = "test") -> list:
    prompt = prompt.lower()
    messages.append({"role": "user", "content": prompt})

    try:
        stream = co.chat_stream(
            model='command-r-plus-08-2024',
            message=prompt,
            temperature=0.7,
            chat_history=CHAT_HISTORY,
            prompt_truncation='OFF',
            connectors=[],
            preamble=PREAMBLE
        )
        
        raw_response = "".join(
            event.text for event in stream if event.event_type == "text-generation"
        )
        
        raw_tasks = [task.strip() for task in raw_response.replace("\n", "").split(",")]
        valid_tasks = [task for task in raw_tasks if task.lower().startswith(FUNCTIONS)]
        
        return valid_tasks

    except Exception as e:
        print(f"[red]Error communicating with Cohere API: {e}[/red]")
        return []

# 7. Interactive Loop for Terminal Testing
if __name__ == "__main__":
    while True:
        try:
            user_input = input(">>> ")
            
            if not user_input.strip() or user_input.strip().lower() in ['exit', 'quit']:
                break
                
            tasks_to_execute = process_query(user_input)
            print(tasks_to_execute)
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break