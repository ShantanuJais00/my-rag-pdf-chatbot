import requests
import json
import os
import sys

# Try to use reportlab or fpdf if available, otherwise just mock a file
try:
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=15)
    pdf.cell(200, 10, txt="The secret password is 'OpenSesame'. The capital of France is Paris.", ln=1, align="C")
    pdf.output("test.pdf")
    print("Created test.pdf using fpdf")
except ImportError:
    try:
        from reportlab.pdfgen import canvas
        c = canvas.Canvas("test.pdf")
        c.drawString(100, 750, "The secret password is 'OpenSesame'. The capital of France is Paris.")
        c.save()
        print("Created test.pdf using reportlab")
    except ImportError:
        print("No pdf generator library found. Cannot create test.pdf")
        sys.exit(1)

# Upload the file
print("\nUploading test.pdf...")
with open("test.pdf", "rb") as f:
    response = requests.post("http://localhost:8000/upload", files={"file": f})
    print("Upload response status:", response.status_code)
    print("Upload response body:", response.text)
    if response.status_code != 200:
        sys.exit(1)

# Query
print("\nQuerying: What is the secret password?")
response = requests.post("http://localhost:8000/query", json={"question": "What is the secret password?"})
print("Query response status:", response.status_code)
print("Query response body:", response.text)
