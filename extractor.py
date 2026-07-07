import pymupdf, pathlib
import pandas as pd

def get_value_after_label(text, label):
    lines = text.splitlines()

    for i, line in enumerate(lines):
        if line.lower() == label.lower():
            return lines[i + 1]

    return "Not found"



print("Enter your PDF file name please: ")
pdf_file = input()

with pymupdf.open(pdf_file) as doc:  # open document
    text = chr(12).join([page.get_text() for page in doc])
# write as a binary file to support non-ASCII characters

invoice_data = {
    "Supplier": get_value_after_label(text, "Supplier"),
    "Invoice Number": get_value_after_label(text, "Invoice Number"),
    "Invoice Date": get_value_after_label(text, "Invoice Date"),
    "Subtotal": get_value_after_label(text, "Subtotal"),
    "Tax": get_value_after_label(text, "Tax"),
    "Total": get_value_after_label(text, "Total")
}

clean_name = pdf_file.removesuffix(".pdf")
df = pd.DataFrame([invoice_data])

pathlib.Path("output").mkdir(exist_ok=True)
pathlib.Path(f"output/{clean_name}.txt").write_bytes(text.encode())
df.to_csv(f"output/{clean_name}.csv", index=False)


print("\n====================================")
print("     PDF INVOICE EXTRACTOR")
print("====================================\n")

print(f"Supplier:         {invoice_data['Supplier']}")
print(f"Invoice Number:   {invoice_data['Invoice Number']}")
print(f"Invoice Date:     {invoice_data['Invoice Date']}")
print(f"Subtotal:         {invoice_data['Subtotal']}")
print(f"Tax:              {invoice_data['Tax']}")
print(f"Total:            {invoice_data['Total']}")

print("\n------------------------------------")
print("Output Files")
print(f"✓ output/{clean_name}.txt")
print(f"✓ output/{clean_name}.csv")
print("------------------------------------")
print("Extraction Complete!")
print("====================================")