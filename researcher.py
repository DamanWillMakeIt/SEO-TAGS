import requests
import re
import io
import os
from bs4 import BeautifulSoup
from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()

def get_doc_data(url):
    """Extracts title and content from Google Docs or Cloudinary PDFs."""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        # CASE 1: Cloudinary or direct PDF
        if url.endswith('.pdf') or 'raw/upload' in url:
            response = requests.get(url, headers=headers)
            remote_file = io.BytesIO(response.content)
            reader = PdfReader(remote_file)
            text = "".join([page.extract_text() + "\n" for page in reader.pages])
            title = text.split('\n')[0][:50] if text else "Extracted PDF"
            return title, text

        # CASE 2: Google Doc
        doc_id_match = re.search(r"/d/([a-zA-Z0-9-_]+)", url)
        if doc_id_match:
            doc_id = doc_id_match.group(1)
            preview_res = requests.get(f"https://docs.google.com/document/d/{doc_id}/preview", headers=headers)
            soup = BeautifulSoup(preview_res.text, 'html.parser')
            title = soup.title.string.replace(" - Google Docs", "").strip() if soup.title else "Untitled Doc"
            content_res = requests.get(f"https://docs.google.com/document/export?id={doc_id}&exportFormat=txt", headers=headers)
            return title, content_res.text

        return None, None
    except Exception as e:
        print(f"⚠️ Fetch Error: {e}")
        return None, None

def fetch_competitor_data(topic):
    """Queries Serper for ranking titles and questions."""
    url = "https://google.serper.dev/search"
    payload = {"q": f"site:youtube.com {topic}", "tbs": "qdr:w"}
    headers = {'X-API-KEY': os.getenv("SERPER_API_KEY")}
    try:
        response = requests.post(url, json=payload, headers=headers).json()
        questions = [q.get('question') for q in response.get('peopleAlsoAsk', [])]
        return {"questions": questions}
    except Exception as e:
        print(f"⚠️ Serper Error: {e}")
        return {"questions": []}