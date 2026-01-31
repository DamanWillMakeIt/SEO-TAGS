from flask import Flask, request, jsonify
from researcher import get_doc_data
from optimizer import generate_seo_package
from pdf_generator import build_and_upload_pdf

app = Flask(__name__)

@app.route('/architect/seo', methods=['POST'])
def seo_endpoint():
    print("\n🚀 [START] New Request Received")
    data = request.get_json()
    doc_link = data.get("doc_link")

    print("🔵 [LOG] Fetching Document...")
    title, script = get_doc_data(doc_link)

    if not title or not script:
        print("🔴 [ERROR] Failed to extract content")
        return jsonify({"error": "Content extraction failed"}), 400

    # 1. AI Generation
    seo_data = generate_seo_package(title, script)
    
    # 2. PDF Generation
    pdf_url = build_and_upload_pdf(seo_data)

    print("✅ [SUCCESS] Process Finished.\n")
    return jsonify({
        "status": "success",
        "pdf_url": pdf_url,
        "title_used": title
    })

if __name__ == '__main__':
    app.run(port=5000)