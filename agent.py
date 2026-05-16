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

def summarise_news(topic):
    print(f"Searching news for: {topic}")
    articles =  search_news(topic)

    news_text = ""

    for article in articles:
        news_text += f"Title: {article['title']}\n"
        news_text += f"Summary: {article['body']}\n"
        news_text += f"URL: {article['url']}\n" 
        news_text += "---\n"


    print("Summarising with AI...")
    prompt = f"""
    Imagine yourself has the best news analyst. Below are recent news articles about "{topic}".
    Read them and write a clean summary covering:
    1. What is happening
    2. Key points
    3. Why it matters

    Articles:
    {news_text}
    """

    summary = ask_Ollama(prompt)

    return summary;

result = summarise_news("Thalapathy Vijay Politics")
print(result)