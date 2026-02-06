
"""- Use OpenAI/Gemini API
- Input: Long text or PDF
- Output: Summary in bullet points

Key Learnings:
✓ API authentication & rate limits
✓ Prompt engineering basics
✓ Token counting and cost management
✓ Error handling (API failures)

Bonus: Add "summary length" control (short/medium/long)"""

from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv
import os

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")    

def get_llm():
    try:
        llm = ChatGroq(
            model="qwen/qwen3-32b",
            temperature=0,
            max_tokens=512,
            # reasoning_format="parsed", # 
            timeout=None,
            max_retries=2,  # Adjust when tool calling are involved
        )
        return llm
    except Exception as e:
        print("model not loaded Error: ", e)
    return None

def loadDoc(file:str):
    loader = PyPDFLoader(file)
    pages = loader.load()[:5]
    out = "\n\n".join([page.page_content for page in pages])
    return out

PROMPT = """
You are a summarizer agent designed to give correct and consize summary of the input texts.
Core Behaviour
- The output summary should be maximum of 450 words.
"""
def main():
    file = "summarizer-agent/file.pdf"
    out = loadDoc(file)
    llm = get_llm()
    messages = [
        ('system', PROMPT),
        ('user', out)
    ]
    res = llm.invoke(messages)
        # Extract token usage
    tokens = res.response_metadata.get('token_usage', {})
    print(f"Input tokens: {tokens.get('prompt_tokens')}")
    print(f"Output tokens: {tokens.get('completion_tokens')}")
    print(f"Total tokens: {tokens.get('total_tokens')}")
    print(res.content)

if __name__ == "__main__":
    main()





"""
ValueError: Unexpected message type: 'System'. Use one of 'human', 'user', 'ai', 'assistant', 'function', 'tool', 'system', or 'developer'.
"""