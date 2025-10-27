# image_name_only_merger.py
import pandas as pd

INPUT_EXCEL = "Mechanisms_Final.xlsx"     # change if your file name differs
OUTPUT_EXCEL = "Mechanisms_With_ImageNames.xlsx"
IMAGE_TEMPLATE = "orgmech_images_full/mech_{num}_13.gif"      # exact format requested

def build_image_names(excel_in=INPUT_EXCEL, excel_out=OUTPUT_EXCEL, template=IMAGE_TEMPLATE):
    df = pd.read_excel(excel_in)

    if "Num" not in df.columns:
        raise ValueError("Excel must contain a 'Num' column.")

    image_names = []
    for val in df["Num"]:
        if pd.isna(val):
            image_names.append(None)
            continue
        # convert numeric floats like 0.0 -> 0
        try:
            num_str = str(int(val))
        except Exception:
            # fallback to string as-is
            num_str = str(val)
        image_names.append(template.format(num=num_str))

    df["Image"] = image_names
    df.to_excel(excel_out, index=False)
    print(f"✅ Wrote {len(df)} rows to {excel_out} (column 'Image' added).")

if __name__ == "__main__":
    build_image_names()
