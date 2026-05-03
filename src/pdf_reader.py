from PyPDF2 import PdfReader

def extract_text_from_pdf(file_path):
    """
    Extract text from a PDF file
    
    Args:
        file_path (str): Path to the PDF file
        
    Returns:
        str: Extracted text
    """
    
    text = ""
    
    try:
        reader = PdfReader(file_path)
        
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
                
    except Exception as e:
        print(f"Error reading PDF: {e}")
    
    return text.strip()