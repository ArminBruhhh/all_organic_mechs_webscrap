# word_generator.py
import os
import pandas as pd
from docx import Document
from docx.shared import Inches
from merger import load_merged_data


def create_word_from_merged(output_path="Mechanisms_Complete.docx"):
    """Generate a Word file with mechanisms, images, and AI points."""
    merged = load_merged_data()
    doc = Document()

    for _, row in merged.iterrows():
        title = row["AI_Title"] if pd.notna(row.get("AI_Title")) else row.get("Name", "Untitled Mechanism")
        doc.add_heading(title, level=2)

        img_path = row.get("Image")
        if img_path and os.path.exists(img_path):
            try:
                doc.add_picture(img_path, width=Inches(4))
            except Exception as e:
                doc.add_paragraph(f"[Error adding image: {e}]")
        else:
            doc.add_paragraph("[Image missing]")

        doc.add_paragraph("Important Points:")
        for p in ["Point1", "Point2", "Point3"]:
            if pd.notna(row.get(p)):
                doc.add_paragraph(row[p], style="List Bullet")

        doc.add_page_break()

    doc.save(output_path)
    print(f"✅ Word file created: {output_path}")


# Allow running directly
if __name__ == "__main__":
    create_word_from_merged()
