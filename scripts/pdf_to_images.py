from pdf2image import convert_from_path
import os
import sys

pdf = sys.argv[1]
output = sys.argv[2]

os.makedirs(output, exist_ok=True)

pages = convert_from_path(
    pdf,
    dpi=300
)

for i, page in enumerate(pages):
    filename = f"{output}/page_{i+1}.png"
    page.save(filename, "PNG")

print("Done:", len(pages), "pages")
