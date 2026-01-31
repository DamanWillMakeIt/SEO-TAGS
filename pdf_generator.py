import os
import tempfile
from fpdf import FPDF
import cloudinary.uploader

class PDF(FPDF):
    def header(self):
        # --- BACKGROUND LOGO (FADED) ---
        try:
            with self.local_context():
                self.set_alpha(0.1)
                self.image("ondemand.svg", x=25, y=60, w=160)
        except: pass
        
        # --- BOTTOM RIGHT LOGO (SOLID) ---
        try:
            # Pushed closer to bottom edge
            self.image("ondemand.svg", x=self.w - 35, y=self.h - 25, w=25) 
        except: pass

        self.set_font('helvetica', 'B', 16)
        self.cell(0, 10, 'TheArchitect: MAX SEO Package', 0, 1, 'C')
        self.ln(5)

    def chapter_body(self, title, content):
        self.set_font('helvetica', 'B', 11)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 8, title, 1, 1, 'L', fill=True)
        
        self.set_font('helvetica', '', 9) 
        clean_text = str(content).encode('latin-1', 'ignore').decode('latin-1')
        self.multi_cell(0, 5, clean_text, border=1)
        self.ln(3)

def build_and_upload_pdf(seo_data):
    print("🔵 [LOG] Generating PDF...")
    fd, temp_path = tempfile.mkstemp(suffix=".pdf")
    
    try:
        pdf = PDF()
        pdf.set_auto_page_break(auto=True, margin=20)
        
        # PAGE 1: TAGS
        pdf.add_page()
        pdf.set_font("helvetica", 'B', 14)
        pdf.cell(0, 10, f"--- 40+ OPTIMIZED TAGS ---", 0, 1)
        pdf.set_font("helvetica", '', 9)
        pdf.multi_cell(0, 5, seo_data.get('tags', 'No Tags Generated'))
        
        # STRATEGIES LOOP
        strategies = seo_data.get('strategies', [])
        
        for i, strategy in enumerate(strategies, 1):
            pdf.add_page()
            
            pdf.set_font("helvetica", 'B', 14)
            pdf.set_fill_color(200, 220, 255)
            pdf.cell(0, 12, f"Strategy {i}: {strategy.get('type', 'Unknown')}", 1, 1, 'C', fill=True)
            pdf.ln(8)
            
            # 1. Long Description
            pdf.chapter_body("Video Description (Long Form)", strategy.get('description', ''))
            
            # 2. Short Pinned Comment
            pdf.chapter_body("Pinned Comment (Short & Crisp)", strategy.get('pinned_comment', ''))
            
            # 3. Community Post
            pdf.chapter_body("Community Post (Teaser)", strategy.get('community_post', ''))
            
            # 4. NEW: Image Prompt
            pdf.chapter_body("AI Image Prompt (Generate this for the post)", strategy.get('image_prompt', 'No prompt generated'))

        pdf.output(temp_path)
        
        res = cloudinary.uploader.upload(temp_path, resource_type="raw")
        print(f"🟢 [LOG] Upload Complete: {res['secure_url']}")
        return res['secure_url']
        
    finally:
        os.close(fd)
        if os.path.exists(temp_path):
            os.remove(temp_path)