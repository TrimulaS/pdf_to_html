# PDF to HTML Converter for AI Processing

A robust, layout-aware PDF preprocessing pipeline built with Python and `PyMuPDF`. This tool intelligently separates graphic data from text content, preparing complex technical documents for AI processing by converting PDFs into structured HTML and Markdown formats while preserving document layout and typography.

## Features

- **Interactive CLI Interface:** Dynamically scans the `input_pdf/` folder, allowing you to select specific files, select all, or deselect before processing
- **Graphic-to-Text Separation:** Intelligently detects and extracts vector graphics, diagrams, and images as standalone resources, while preserving structured text content
- **Heuristic Vector Sensing:** Intercepts pages with high concentrations of vector paths (flowcharts, time-sequence diagrams, frame structures) and renders them as crisp, standalone images to prevent layout disintegration
- **Dual Output Formats:** Generates both Markdown (with isolated images) and pixel-perfect HTML files with autonomous, portable directory structures
- **Layout-Exact HTML Canvas:** Maps coordinates using typographic points (pt) aligned to original printable page bounds, ensuring correct font proportions, margins, and alignments in modern web browsers
- **AI-Ready Output:** Structured separation of text and graphics makes documents ideal for vector databases, RAG pipelines, and multimodal AI processing

## Project Structure

```
.
├── pdf_converter.py         # Main pipeline script
├── input_pdf/               # [INPUT] Drop your source PDF documents here
├── output_md/               # [OUTPUT] Structured Markdown + isolated image folders
└── output_html/             # [OUTPUT] Sandboxed HTML viewer packages with assets
```

## Prerequisites

Ensure you have **Python 3.8+** installed.

### Required Dependencies

```bash
pip install pymupdf markdown
```

- **PyMuPDF**: Provides structural PDF extraction and vector path analysis
- **markdown**: Enables structured markdown parsing and generation

## Installation & Setup

1. **Clone or copy the repository:**
   ```bash
   git clone https://github.com/TrimulaS/pdf_to_html.git
   cd pdf_to_html
   ```

2. **Install dependencies:**
   ```bash
   pip install pymupdf markdown
   ```

3. **Prepare input directory:**
   - Run the script once, or manually create an `input_pdf/` folder in the project root
   - The script will auto-initialize missing directories on first run

## Usage

### Basic Workflow

1. **Place your PDF files** in the `input_pdf/` folder
2. **Run the converter:**
   ```bash
   python3 pdf_converter.py
   ```

3. **Use the CLI interface** to select which PDFs to process:
   - Type a file **index number** (e.g., `1`, `3`) to toggle selection
   - Enter **`A`** to select all files
   - Enter **`D`** to clear all selections
   - Enter **`P`** to proceed with processing

4. **Retrieve outputs:**
   - Structured Markdown files in `output_md/`
   - Layout-exact HTML pages in `output_html/`
   - Images and graphics isolated in respective folders

### Example Session

```
Available PDFs to process:
1. [ ] technical_spec_v1.pdf
2. [✓] ieee_standard.pdf
3. [ ] whitepaper.pdf

Select files (enter index to toggle, A=all, D=clear, P=proceed): A
Select files (enter index to toggle, A=all, D=clear, P=proceed): P

Processing 3 files...
✓ technical_spec_v1.pdf → output_md/technical_spec_v1/ + output_html/technical_spec_v1.html
✓ ieee_standard.pdf → output_md/ieee_standard/ + output_html/ieee_standard.html
✓ whitepaper.pdf → output_md/whitepaper/ + output_html/whitepaper.html
```

## Configuration

### Application Settings

Open `pdf_converter.py` and modify the `SETTINGS` dictionary to customize output:

```python
SETTINGS = {
    "SAVE_MD": True,           # Generate structured .md files alongside images
    "SAVE_HTML": True,         # Generate pixel-perfect, standalone .html files
    "IMAGE_DPI": 300,          # Resolution for extracted graphics (dots per inch)
    "EXTRACT_GRAPHICS": True,  # Separate graphics from text
    "PRESERVE_LAYOUT": True,   # Maintain original document layout
    "MARKDOWN_FORMAT": True,   # Structured markdown with embedded references
}
```

### Key Options

| Setting | Default | Description |
|---------|---------|-------------|
| `SAVE_MD` | `True` | Generates structured markdown files with separated images |
| `SAVE_HTML` | `True` | Creates standalone HTML preview files |
| `EXTRACT_GRAPHICS` | `True` | Separates vector graphics and raster images from text |
| `PRESERVE_LAYOUT` | `True` | Maintains original document typography and spacing |
| `IMAGE_DPI` | `300` | Resolution for extracted graphics (affects file size and quality) |

## Output Structure

### Markdown Output

```
output_md/
└── document_name/
    ├── document_name.md      # Main content with inline image references
    ├── images/
    │   ├── page_1_graphic.png
    │   ├── page_2_diagram.png
    │   └── page_3_chart.svg
    └── metadata.json         # Document metadata and page mapping
```

### HTML Output

```
output_html/
└── document_name.html        # Standalone, fully sandboxed HTML file
                              # Includes all graphics as embedded base64 or local assets
```

## Use Cases

### AI & Machine Learning
- **Vector Database Ingestion:** Clean text separation enables efficient embedding and retrieval
- **Multimodal RAG Pipelines:** Graphics remain as high-quality images for vision-language models
- **Document Classification:** Structured format facilitates automated document understanding

### Enterprise Document Processing
- **Technical Documentation:** Preserves complex layouts, diagrams, and typography
- **Compliance & Legal:** Maintains document fidelity for audit trails
- **Knowledge Management:** Organizes content for searchable knowledge bases

### Research & Analysis
- **Academic Papers:** Extracts figures, equations, and structured text separately
- **Standards & Specifications:** Handles complex technical diagrams (IEEE, ISO, etc.)
- **Report Generation:** Recreates layouts for consistent formatting

## Advanced Features

### Heuristic Vector Detection

The tool automatically detects pages with high vector path concentrations and renders them as images to prevent text explosion and layout corruption:
- Analyzes vector density per page
- Configurable threshold for auto-conversion
- Maintains text searchability in preserved regions

### Autonomous Directory Structure

Each output document folder is self-contained:
- Uses relative paths for portability
- No external dependencies required
- Easy to version control or archive
- Compatible with modern web browsers (HTML) and markdown readers

### Typographic Preservation

HTML output maintains:
- Font families, sizes, and weights
- Original margins and padding
- Text alignment and justification
- Color and styling information

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'fitz'"
**Solution:** Ensure PyMuPDF is installed:
```bash
pip install --upgrade pymupdf
```

### Issue: Output files are missing or incomplete
**Solution:** Check permissions on output directories:
```bash
chmod 755 output_md output_html input_pdf
```

### Issue: Graphics quality is too low
**Solution:** Increase `IMAGE_DPI` in the `SETTINGS` dictionary (higher values = better quality, larger files)

### Issue: HTML layout appears broken in browser
**Solution:** Ensure your browser supports HTML5 and CSS3. Try opening with a modern browser (Chrome, Firefox, Safari, Edge)

## Performance Tips

- **Large PDFs:** Process in batches (50-100 pages per batch) for better performance
- **High-Resolution Output:** Increase `IMAGE_DPI` gradually; test before full batch processing
- **Memory Usage:** For PDFs >500 pages, consider increasing system memory or processing serially

## File Format Support

- **Input:** PDF (standard and encrypted with password support)
- **Output (Markdown):** `.md` with embedded image references (`.png`, `.jpg`, `.svg`)
- **Output (HTML):** Standalone `.html` files with embedded assets

## License

[Specify your license here]

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -m 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## Support & Issues

For bugs, feature requests, or questions:
- Open an [Issue](https://github.com/TrimulaS/pdf_to_html/issues)
- Check existing issues for solutions
- Provide PDF sample (if shareable) for complex issues

## Citation

If you use this tool in academic or research work, please cite:

```bibtex
@software{pdf_to_html_2026,
  title={PDF to HTML Converter for AI Processing},
  author={TrimulaS},
  year={2026},
  url={https://github.com/TrimulaS/pdf_to_html}
}
```

## Roadmap

- [ ] Batch processing with progress tracking
- [ ] REST API for integration with other tools
- [ ] Support for scanned PDFs (OCR integration)
- [ ] Custom CSS styling templates for HTML output
- [ ] Performance optimization for 1000+ page documents
- [ ] Docker containerization for easy deployment

---

**Last Updated:** June 2026  
**Maintainer:** TrimulaS
