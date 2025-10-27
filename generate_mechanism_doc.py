import os
import pandas as pd
from docx import Document
from docx.shared import Inches

# === CONFIG ===
INPUT_EXCEL = "Mechanisms_With_ImageNames.xlsx"   # your Excel file
OUTPUT_DOCX = "Mechanisms_Complete.docx"          # output file

def generate_doc(excel_file=INPUT_EXCEL, output_file=OUTPUT_DOCX):
    df = pd.read_excel(excel_file)
    doc = Document()

    for _, row in df.iterrows():
        normal_title = str(row.get("Title", "Untitled Mechanism"))
        ai_title = str(row.get("AI_Title", "")).strip()

        # Add both titles
        doc.add_heading(normal_title, level=2)
        if ai_title and ai_title.lower() != "nan":
            doc.add_paragraph(f"AI Title: {ai_title}", style="Intense Quote")

        # Add mechanism image
        img_path = str(row.get("Image", "")).strip()
        if img_path and os.path.exists(img_path):
            doc.add_picture(img_path, width=Inches(4))
        else:
            doc.add_paragraph("[Image missing]")

        # Add important points
        doc.add_paragraph("Important Points:")
        for point_col in ["Point1", "Point2", "Point3"]:
            point = row.get(point_col)
            if pd.notna(point) and str(point).strip():
                doc.add_paragraph(str(point), style="List Bullet")

        doc.add_page_break()

    doc.save(output_file)
    print(f"✅ Word file created successfully: {output_file}")

if __name__ == "__main__":
    generate_doc()
