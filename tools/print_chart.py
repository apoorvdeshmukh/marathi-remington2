#!/usr/bin/env python3
"""Prints docs/typing-chart.html to the PDF and page images in docs/.

Needs: pip install playwright && playwright install chromium, the Noto Sans
Devanagari font, and pdftoppm (poppler-utils).
"""
import subprocess

from playwright.sync_api import sync_playwright

from layout import ROOT

DOCS = ROOT / "docs"
PDF = DOCS / "marathi_remington2_typing_chart.pdf"
FOOTER = (
    '<div style="font-size:8px;width:100%;text-align:center;color:#666">Marathi Remington 2 &nbsp; '
    '<span class="pageNumber"></span> / <span class="totalPages"></span></div>'
)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto((DOCS / "typing-chart.html").as_uri())
    page.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True,
             display_header_footer=True, header_template="<span></span>", footer_template=FOOTER)
    browser.close()
subprocess.run(["pdftoppm", "-r", "200", "-png", str(PDF), str(DOCS / "images" / "chart-page")], check=True)
