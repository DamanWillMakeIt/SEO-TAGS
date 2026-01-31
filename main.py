from researcher import fetch_competitor_data, get_google_doc_text
from optimizer import finalize_metadata
from engagement import generate_engagement_plan
from pdf_generator import build_and_upload_pdf

def run_seo_agent(input_data):
    """
    input_data: { "title": "...", "script": "...", "doc_link": "..." }
    """
    title = input_data.get("title")
    script_content = input_data.get("script")
    doc_link = input_data.get("doc_link")

    # If a link is provided, fetch the script content from it
    if doc_link and not script_content:
        print(f"🔗 Fetching script from Google Doc...")
        script_content = get_google_doc_text(doc_link)

    print(f"🚀 Processing SEO for: {title}")

    # 1. Competitor & Question Research
    research = fetch_competitor_data(title)

    # 2. Logic to generate initial tags based on Script (Placeholder for your tag generator)
    # For now, we'll use a sample list
    initial_tags = ["cricket", "analysis", "dhoni", "trending"] 

    # 3. Apply Stealth Watermark
    formatted_tags = finalize_metadata(initial_tags)

    # 4. Engagement Plan
    pinned, community = generate_engagement_plan(title, research['questions'])

    # 5. PDF Generation
    data_packet = {
        "tags": formatted_tags,
        "pinned_comment": pinned,
        "community_text": community['text'],
        "image_prompt": community['image_prompt']
    }
    
    pdf_url = build_and_upload_pdf(data_packet)
    return pdf_url

if __name__ == "__main__":
    # Example 1: Direct Title and Script
    payload_1 = {
        "title": "Dhoni's Secret Strategy",
        "script": "In this video we talk about MS Dhoni..."
    }

    # Example 2: Title and Google Doc Link
    payload_2 = {
        "title": "IPL 2026 Prediction",
        "doc_link": "https://docs.google.com/document/d/YOUR_DOC_ID_HERE/edit"
    }

    url = run_seo_agent(payload_1)
    print(f"\n✅ Package Ready! Link: {url}")