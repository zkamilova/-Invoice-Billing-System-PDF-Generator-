# 🧾 Invoice / Billing System (PDF Generator)

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_invoice(filename, customer_name, items):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 750, "INVOICE")

    c.setFont("Helvetica", 12)
    c.drawString(50, 700, f"Customer: {customer_name}")

    y = 650
    total = 0

    c.drawString(50, y, "Items:")
    y -= 30

    for item_name, price in items:
        c.drawString(60, y, f"{item_name} - ${price}")
        total += price
        y -= 20

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y - 20, f"Total: ${total}")

    c.save()

# MISOL
items = [
    ("Laptop", 800),
    ("Mouse", 20),
    ("Keyboard", 50)
]

create_invoice("invoice.pdf", "John Doe", items)