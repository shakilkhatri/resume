from playwright.sync_api import sync_playwright

url = "https://shakil-khatri-resume.vercel.app/"
pdf_path = "Resume - Shakil Khatri.pdf"
paper_size = "A4"
scale = 0.6

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page()
    page.goto(url, wait_until="networkidle")
    page.pdf(path=pdf_path, format=paper_size, scale=scale, print_background=True)
    browser.close()
