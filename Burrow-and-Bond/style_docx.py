import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Inches

def modify_styles():
    doc = docx.Document("custom-reference.docx")
    styles = doc.styles

    # Helper to style a paragraph style
    def style_para(style_name, indent=0):
        if style_name in styles:
            style = styles[style_name]
            style.font.name = "Georgia"
            style.font.size = Pt(11)
            # Alignment: JUSTIFY
            style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            # First line indent
            if indent > 0:
                style.paragraph_format.first_line_indent = Inches(indent)
            else:
                style.paragraph_format.first_line_indent = 0
            # Line spacing (1.5 lines roughly)
            style.paragraph_format.line_spacing = 1.15
            style.paragraph_format.space_after = Pt(0)
    
    # Normal is the base style
    style_para("Normal", indent=0.25)
    
    # First Paragraph is used by pandoc right after a header
    style_para("First Paragraph", indent=0)
    
    # Also update Body Text if pandoc uses it
    style_para("Body Text", indent=0.25)

    doc.save("custom-reference.docx")
    print("Updated custom-reference.docx styles successfully.")

if __name__ == "__main__":
    modify_styles()
