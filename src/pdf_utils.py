import markdown
from weasyprint import HTML, CSS

def markdown_to_pdf(markdown_text: str, output_filename: str):
    """
    Converts markdown text to a PDF file with basic styling.
    """
    html_content = markdown.markdown(markdown_text)
    
    # Basic CSS for clean looking CV/Letter
    css_content = """
    body {
        font-family: 'Helvetica', 'Arial', sans-serif;
        line-height: 1.6;
        color: #333;
        margin: 40px;
    }
    h1 {
        color: #2c3e50;
        border-bottom: 2px solid #ecf0f1;
        padding-bottom: 10px;
    }
    h2 {
        color: #34495e;
        margin-top: 20px;
    }
    strong {
        color: #2c3e50;
    }
    ul {
        padding-left: 20px;
    }
    """
    
    html = HTML(string=html_content)
    css = CSS(string=css_content)
    
    html.write_pdf(target=output_filename, stylesheets=[css])
    print(f"PDF salvo em: {output_filename}")
