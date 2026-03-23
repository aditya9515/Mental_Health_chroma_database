import os
import re
from langchain_community.document_loaders import PyPDFLoader

# ===== CONFIG =====
PDF_PATH = "pdfs/wellbeing-team-cbt-workshop-booklet-2016.pdf"
OUTPUT_DIR = "data/raw_sources"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ===== LOAD PDF =====
loader = PyPDFLoader(PDF_PATH)
pages = loader.load()

# Merge all pages into one string
full_text = "\n".join(p.page_content for p in pages)

# ===== NORMALIZE TEXT =====
# Fix common PDF line-break issues:
# Join lines that are clearly part of same heading sentence
full_text = re.sub(r"\n(?=[a-z])", " ", full_text)
# Example:
# "Based Approach" line continuing from previous line

# ===== SPLIT INTO TOOL SECTIONS =====
# Match:
# Tool <number> :   OR
# Tool <number> -
# Using lookahead so heading is preserved

pattern = r"(?=Tool\s+\d+\s*[:\-])"

sections = re.split(pattern, full_text)

# Remove any leading junk before first tool
sections = [s.strip() for s in sections if s.strip().startswith("Tool")]

# ===== PROCESS SECTIONS =====
tool_blocks = []

for section in sections:
    lines = section.strip().split("\n")
    # First line = main heading
    main_heading = re.sub(r"\s+", " ", lines[0].strip())

    # Second line (if exists and not another Tool heading) = subheading
    sub_heading = ""
    if len(lines) > 1 and not re.match(r"Tool\s+\d+", lines[1]):
        sub_heading = re.sub(r"\s+", " ", lines[1].strip())

    # Build unique display heading
    if sub_heading:
        combined_heading = f"{main_heading} - {sub_heading}"
    else:
        combined_heading = main_heading

    tool_blocks.append((combined_heading, section.strip()))


# ===== SAVE TO TXT FILES =====
MAX_FILENAME_LENGTH = 120  # safe limit

for heading, block in tool_blocks:
    # Keep only first 8–10 words from heading
    short_heading = " ".join(heading.split()[:10])

    clean_name = re.sub(r"[^a-zA-Z0-9]+", "_", short_heading).strip("_")

    # Truncate to safe length
    clean_name = clean_name[:MAX_FILENAME_LENGTH]

    file_path = os.path.join(OUTPUT_DIR, f"{clean_name}.txt")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(block)

    print(f"✅ Saved: {clean_name}.txt")
