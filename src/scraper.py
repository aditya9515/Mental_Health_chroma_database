from bs4 import BeautifulSoup
import requests
import os


directort = "data/raw_sources"


def get_doc(url: str) -> str:
    response = requests.get(url)
    print("Status code:", response.status_code)
    return response.text


def parcer(html_doc: str) -> str:
    soup = BeautifulSoup(html_doc, "html.parser")
    print("Extracted text length:", len(soup.get_text()))
    return soup.get_text()


if __name__ == "__main__":
    url = "https://igotanoffer.com/blogs/tech/google-resume-examples-tips"
    html_doc = get_doc(url)
    text = parcer(html_doc)
    text = "\n".join(
        line for line in text.splitlines() if line.strip()
    )
    with open(os.path.join(directort, "scrap2.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print("Sample extracted text:\n", text[:500])
    print("Done.")
