import requests
from ddgs import DDGS

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "mistral"

def search_news(topic):
    with DDGS() as ddgs:
        result = list(ddgs.news(topic+ ' news' ,max_results=5))
    return result;


def ask_Ollama(prompt):
    payload = {
        "model" : OLLAMA_MODEL,
        "prompt" : prompt,
        "stream" : False
    }

    try:
        response = requests.post(OLLAMA_URL,json=payload,timeout=180)
        result = response.json()
        return result["response"]
    except requests.exceptions.ConnectionError:
        print("Ollama is not running.")


news = search_news("Thalapathy Vijay")
print(news);