from google import genai
import os
import re
from dotenv import load_dotenv

load_dotenv()

# Initialize the Gemini Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_engagement_plan(title, script, research_questions):
    """
    Generates 3 high-quality versions of YouTube metadata and engagement hooks.
    Ensures structural labels like 'PROJECT:' are removed.
    """
    
    # 1. Clean the title of structural prefixes (Project:, Title:, etc.)
    clean_title = re.sub(r'^(PROJECT|TITLE|Niche|Duration):', '', title, flags=re.IGNORECASE).strip()
    
    # 2. Prepare the AI Prompt
    prompt = f"""
    Act as a Viral YouTube Strategist and Copywriter. 
    
    VIDEO TITLE: {clean_title}
    VIDEO SCRIPT: {script}
    COMPETITOR QUESTIONS: {research_questions}

    TASK:
    Generate 3 distinct VERSIONS of the following metadata. 
    Each version must include:
    1. A Pinned Comment: Designed to spark intense discussion or a "comment war."
    2. A Community Post: A poll or teaser including a specific AI Image Prompt.
    3. A Video Description: SEO-optimized with a hook, summary, and 'spoken keywords'.

    STRICT RULES:
    - DO NOT use the words 'Project', 'Niche', or 'Duration' in the text.
    - Write like a human creator, not a corporate bot.
    - Version A: Controversial & Edgy (Psychological hooks)
    - Version B: Empathetic & Story-driven (Relatable struggle)
    - Version C: Short, Punchy & Mystery-focused (Curiosity gap)
    """

    try:
        # 3. Call Gemini 2.0 Flash
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        
        # Return the raw text to be formatted in the PDF
        return response.text
        
    except Exception as e:
        print(f"❌ Engagement AI Error: {e}")
        return "Failed to generate engagement versions. Please check API quota."

if __name__ == "__main__":
    # Quick Test
    test_title = "PROJECT: Escape the Marriage Trap"
    test_script = "Why more people are choosing freedom over traditional paths..."
    print(generate_engagement_plan(test_title, test_script, []))