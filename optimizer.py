from google import genai
from google.genai.types import GenerateContentConfig
import os
import re
import json
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def _inject_watermark(tags_str, watermark):
    """Manually forces the watermark into the tags list."""
    tags = [t.strip() for t in tags_str.split(',')]
    tags = list(set(tags))
    if watermark not in tags:
        mid_point = len(tags) // 2
        tags.insert(mid_point, watermark)
    return ", ".join(tags)

def generate_seo_package(title, script, watermark="ondemand"):
    print(f"\n🔵 [LOG] Cleaning Title: {title}")
    clean_title = re.sub(r'^(PROJECT|TITLE|Niche|Duration):', '', title, flags=re.IGNORECASE).strip()
    
    print(f"🔵 [LOG] Sending Script to Gemini 2.0 (Mode: HYBRID - Long Desc / Short Comments)...")
    
    prompt = f"""
    You are an elite YouTube Growth Hacker.
    
    INPUT:
    Title: {clean_title}
    Script Snippet: {script[:4000]}
    
    TASK:
    Generate a JSON object containing 3 distinct SEO strategies.
    
    CRITICAL REQUIREMENTS:
    1. **TAGS**: Generate 35-40 high-traffic tags.
    2. **DESCRIPTIONS (Keep these LONG)**: Must be 150+ words. detailed mini-articles.
    3. **PINNED COMMENT (Keep these SHORT)**: Crisp, punchy, max 2 sentences. High engagement questions only.
    4. **IMAGE PROMPT**: For each strategy, write a specific AI art prompt (for Midjourney/DALL-E) that matches the vibe of the community post.
    
    OUTPUT FORMAT (STRICT JSON):
    {{
      "tags": "tag1, tag2, tag3... (comma separated)", 
      "strategies": [
        {{
          "type": "Controversial (High CTR)",
          "description": "...",
          "pinned_comment": "Short, punchy question.",
          "community_post": "...",
          "image_prompt": "Cinematic 8k render of..."
        }},
        {{
          "type": "Story-Driven (Relatable)",
          "description": "...",
          "pinned_comment": "Short emotional hook.",
          "community_post": "...",
          "image_prompt": "Digital art style illustration of..."
        }},
        {{
          "type": "Mystery (Curiosity Gap)",
          "description": "...",
          "pinned_comment": "Short curiosity teaser.",
          "community_post": "...",
          "image_prompt": "Abstract mystery concept..."
        }}
      ]
    }}
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
            config=GenerateContentConfig(response_mime_type="application/json")
        )
        
        print("🟢 [LOG] Received Response. Parsing JSON...")
        
        raw_text = response.text.strip()
        if raw_text.startswith("```json"): raw_text = raw_text[7:]
        if raw_text.endswith("```"): raw_text = raw_text[:-3]
        
        data = json.loads(raw_text)
        
        # Inject Watermark
        original_tags = data.get("tags", "")
        data["tags"] = _inject_watermark(original_tags, watermark)
        
        return data
        
    except Exception as e:
        print(f"🔴 [ERROR] AI Generation Failed: {e}")
        return {
            "tags": f"error, {watermark}, failed",
            "strategies": []
        }