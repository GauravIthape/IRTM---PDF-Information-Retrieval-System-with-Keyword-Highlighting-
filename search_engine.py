import os
import fitz  # PyMuPDF

PDF_FOLDER = "pdfs"

def search_word_detailed(keyword, filename):
    path = os.path.join(PDF_FOLDER, filename)
    doc = fitz.open(path)

    results = []
    total_count = 0

    for page_num in range(len(doc)):
        page = doc[page_num]

        # Extract text as blocks -> lines
        blocks = page.get_text("blocks")

        for block in blocks:
            text = block[4]  # actual text
            lines = text.split('\n')

            for line_no, line in enumerate(lines, start=1):
                count = line.lower().count(keyword.lower())
                if count > 0:
                    total_count += count
                    results.append({
                        "page": page_num + 1,
                        "line_no": line_no,
                        "line_text": line.strip(),
                        "count": count
                    })

    doc.close()
    return total_count, results