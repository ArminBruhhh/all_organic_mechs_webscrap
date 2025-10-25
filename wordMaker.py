from merger import os  ,Document ,merged ,Inches ,pd , Name



doc = Document()

for _, row in merged.iterrows():
    doc.add_heading(row["AI_Title"] if pd.notna(row["AI_Title"]) else row["Name"], level=2)
    img_path = row.get("Image")
    if img_path and os.path.exists(img_path):
        doc.add_picture(img_path, width=Inches(4))
    else:
        doc.add_paragraph("[Image missing]")
    doc.add_paragraph("Important Points:")
    for p in ["Point1", "Point2", "Point3"]:
        if pd.notna(row[p]):
            doc.add_paragraph(row[p], style="List Bullet")
    doc.add_page_break()

doc.save("Mechanisms_Complete.docx")
print("✅ Word file created: Mechanisms_Complete.docx")