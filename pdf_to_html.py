import os
import sys
import shutil
import fitz  # PyMuPDF

# ================= APPLICATION SETTINGS =================
SETTINGS = {
    "SAVE_MD": True,   
    "SAVE_HTML": True,  
    
    "INPUT_DIR": "./input_pdf",
    "OUTPUT_MD_DIR": "./output_md",
    "OUTPUT_HTML_DIR": "./output_html"
}
# ========================================================

def setup_directories():
    """Initializes workspace layout zones."""
    os.makedirs(SETTINGS["INPUT_DIR"], exist_ok=True)
    os.makedirs(SETTINGS["OUTPUT_MD_DIR"], exist_ok=True)
    os.makedirs(SETTINGS["OUTPUT_HTML_DIR"], exist_ok=True)

def scan_input_pdfs():
    """Scans the designated folder for candidate PDF targets."""
    if not os.path.exists(SETTINGS["INPUT_DIR"]):
        return []
    return sorted([f for f in os.listdir(SETTINGS["INPUT_DIR"]) if f.lower().endswith('.pdf')])

def process_pdf_strictly(pdf_path, pdf_basename):
    print(f"\n[EXEC] Running precise layout and style capture for: {os.path.basename(pdf_path)}...")
    
    # Establish fully autonomous workspace directories
    md_extracted_dir = os.path.join(SETTINGS["OUTPUT_MD_DIR"], f"{pdf_basename}_extracted")
    md_images_dir = os.path.join(md_extracted_dir, "images")
    
    html_extracted_dir = os.path.join(SETTINGS["OUTPUT_HTML_DIR"], f"{pdf_basename}_isolated")
    html_images_dir = os.path.join(html_extracted_dir, "html_images")
    
    os.makedirs(md_images_dir, exist_ok=True)
    os.makedirs(html_images_dir, exist_ok=True)
    
    try:
        doc = fitz.open(pdf_path)
        print(f"[INFO] Successfully opened PDF. Total pages: {len(doc)}")
    except Exception as e:
        print(f"[ERROR] Could not open PDF file. Details: {e}")
        return

    markdown_lines = []
    html_pages_content = []
    dynamic_css_styles = set()  
    global_image_counter = 0
    
    for page_num in range(len(doc)):
        print(f"       -> Processing page {page_num + 1}/{len(doc)}...", end="\r")
        try:
            page = doc[page_num]
            page_rect = page.rect
            page_width_pt = page_rect.x1
            page_height_pt = page_rect.y1
            
            # --- 1. MARKDOWN RECOVERY ---
            blocks = page.get_text("blocks")
            blocks.sort(key=lambda b: (b[1], b[0]))
            for b in blocks:
                x0, y0, x1, y1, text, block_no, block_type = b
                if y0 < 50 or y1 > (page_height_pt - 50):  
                    continue
                cleaned = text.strip()
                if cleaned:
                    markdown_lines.append(cleaned + "\n")
            
            # --- 2. INTELLIGENT VECTOR SNAPSHOT HEURISTIC ---
            drawings = page.get_drawings()
            if len(drawings) > 25:
                image_name = f"page_{page_num+1}_diagram.png"
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # Crisp high-res image render
                
                md_img_path = os.path.join(md_images_dir, image_name)
                html_img_path = os.path.join(html_images_dir, image_name)
                pix.save(md_img_path)
                shutil.copy(md_img_path, html_img_path)
                
                markdown_lines.append(f"\n![Complex Diagram Asset](images/{image_name})\n")
                
                # Render diagram page with matching Typographic Points dimensions
                html_pages_content.append(f"""
                <div class="page-container" style="width: {page_width_pt}pt; height: {page_height_pt}pt;">
                    <img src="html_images/{image_name}" style="width: 100%; height: 100%; object-fit: contain; display: block;" />
                </div>
                """)
                continue

            # --- 3. STANDARD INLINE ASSET RECOVERY ---
            image_list = page.get_images(full=True)
            for img_info in image_list:
                xref = img_info[0]
                base_image = doc.extract_image(xref)
                img_filename = f"inline_p{page_num+1}_{global_image_counter}.{base_image['ext']}"
                
                md_img_path = os.path.join(md_images_dir, img_filename)
                html_img_path = os.path.join(html_images_dir, img_filename)
                
                with open(md_img_path, "wb") as f:
                    f.write(base_image["image"])
                shutil.copy(md_img_path, html_img_path)
                
                markdown_lines.append(f"\n![](images/{img_filename})\n")
                global_image_counter += 1

            # --- 4. EXACT LAYOUT PARSING LAYER ---
            raw_html_page = page.get_text("html")
            
            # Extract internal structural CSS stylesheets from the page head dump
            css_start = raw_html_page.find("<style>")
            css_end = raw_html_page.find("</style>")
            if css_start != -1 and css_end != -1:
                css_body = raw_html_page[css_start+7:css_end]
                for line in css_body.split("\n"):
                    cleaned_line = line.strip()
                    if cleaned_line and not cleaned_line.startswith("div.page"):
                        dynamic_css_styles.add(cleaned_line)

            # Route internal images locally
            corrected_html_page = raw_html_page.replace('src="', 'src="html_images/')
            
            # Clean outer layout structural container definitions
            start_div_idx = corrected_html_page.find('<div class="page"')
            if start_div_idx != -1:
                tag_end_idx = corrected_html_page.find('>', start_div_idx)
                inner_body = corrected_html_page[tag_end_idx+1:]
                
                last_div_idx = inner_body.rfind('</div>')
                if last_div_idx != -1:
                    inner_body = inner_body[:last_div_idx]
            else:
                inner_body = corrected_html_page

            # Lock layout architecture directly into native Typographic Points (pt)
            html_pages_content.append(f"""
            <div class="page-container" style="width: {page_width_pt}pt; height: {page_height_pt}pt;">
                <div class="page" style="width: {page_width_pt}pt; height: {page_height_pt}pt; position: absolute; top:0; left:0;">
                    {inner_body}
                </div>
            </div>
            """)
                
        except Exception as page_err:
            print(f"\n[WARNING] Error skipped on page {page_num + 1}: {page_err}")
            continue

    print(f"\n[INFO] Finished page iteration parsing loop.")
    
    # --- SAVE MARKDOWN SYSTEM ASSETS ---
    if SETTINGS["SAVE_MD"]:
        try:
            md_file_path = os.path.join(md_extracted_dir, f"{pdf_basename}.md")
            with open(md_file_path, "w", encoding="utf-8") as f:
                f.write("\n".join(markdown_lines))
            print(f"[SUCCESS] Markdown corpus saved: {md_file_path}")
        except Exception as e:
            print(f"[ERROR] Failed saving Markdown data: {e}")
        
    # --- SAVE HTML INTERFACE ASSETS ---
    if SETTINGS["SAVE_HTML"]:
        try:
            html_file_path = os.path.join(html_extracted_dir, f"{pdf_basename}.html")
            all_pages_html = "\n".join(html_pages_content)
            compiled_styles = "\n        ".join(list(dynamic_css_styles))
            
            final_html_document = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Preserved Accurate PDF Layout Layer</title>
    <style>
        body {{ 
            background-color: #525659; 
            margin: 0; 
            padding: 30px 20px; 
            display: flex; 
            flex-direction: column; 
            align-items: center;
        }}
        /* Strictly locks style properties down to the identical native pt framework */
        .page-container {{
            position: relative !important;
            background-color: #ffffff !important;
            border: none !important;
            box-shadow: 0 4px 12px rgba(0,0,0,0.3);
            margin-bottom: 30px;
            overflow: hidden;
            box-sizing: border-box;
        }}
        div.page {{
            position: absolute !important;
            top: 0 !important;
            left: 0 !important;
            margin: 0 !important;
            border: none !important;
            background: #ffffff !important;
        }}
        p {{ 
            margin: 0 !important; 
            padding: 0 !important; 
            position: absolute !important; 
        }}
        
        /* --- Dynamic Font Classes Recovered from Source Layout Engine --- */
        {compiled_styles}
    </style>
</head>
<body>
    {all_pages_html}
</body>
</html>"""
            
            with open(html_file_path, "w", encoding="utf-8") as f:
                f.write(final_html_document)
            print(f"[SUCCESS] Exact-Layout HTML package saved: {html_file_path}")
        except Exception as e:
            print(f"[ERROR] Failed compiling HTML webpage: {e}")

    if not SETTINGS["SAVE_MD"]:
        shutil.rmtree(md_extracted_dir, ignore_errors=True)

def interactive_selection_menu(pdf_list):
    selected_indices = set()
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=== Multimodal RAG Ingestion Layer Tool ===")
        print(f"Current Settings: SAVE_MD={SETTINGS['SAVE_MD']}, SAVE_HTML={SETTINGS['SAVE_HTML']}\n")
        print("Available PDF Documents inside 'input_pdf/':")
        
        for idx, pdf in enumerate(pdf_list):
            status_char = "[X]" if idx in selected_indices else "[ ]"
            print(f"  {status_char} ({idx + 1}) {pdf}")
            
        print("\nGlobal Commands:")
        print("  [A] Select All")
        print("  [D] Deselect All")
        print("  [P] Proceed to Processing")
        print("  [Q] Exit Program")
        
        user_input = input("\nEnter item number to toggle, or a global command key: ").strip().lower()
        
        if user_input == 'q':
            print("Operation aborted by user.")
            sys.exit(0)
        elif user_input == 'p':
            if not selected_indices:
                input("\n[ALERT] No files selected. Press Enter to continue...")
                continue
            return [pdf_list[i] for i in selected_indices]
        elif user_input == 'a':
            selected_indices = set(range(len(pdf_list)))
        elif user_input == 'd':
            selected_indices.clear()
        elif user_input.isdigit():
            target_idx = int(user_input) - 1
            if 0 <= target_idx < len(pdf_list):
                if target_idx in selected_indices:
                    selected_indices.remove(target_idx)
                else:
                    selected_indices.add(target_idx)

def main():
    setup_directories()
    pdf_list = scan_input_pdfs()
    
    if not pdf_list:
        print("=== Multimodal RAG Ingestion Layer Tool ===")
        print(f"\n[NOTICE] No PDF files found inside: '{SETTINGS['INPUT_DIR']}'")
        return

    selected_pdfs = interactive_selection_menu(pdf_list)
    print(f"\nConfirmed Selection queue size: {len(selected_pdfs)} file(s). Running pipeline...\n")
    
    for pdf in selected_pdfs:
        pdf_basename = os.path.splitext(pdf)[0]
        pdf_full_input_path = os.path.join(SETTINGS["INPUT_DIR"], pdf)
        
        print("=" * 60)
        print(f"Processing target: {pdf}")
        print("=" * 60)
        
        process_pdf_strictly(pdf_full_input_path, pdf_basename)

    print("\n" + "=" * 60)
    print("Batch Processing Pipeline Finished Successfully!")
    print("=" * 60)

if __name__ == "__main__":
    main()
