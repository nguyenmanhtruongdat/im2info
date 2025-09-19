from ocrspace import OCRSpaceClient
import base64

API_KEY = "K88888895688957"
client = OCRSpaceClient(api_key=API_KEY)

# 1. Test từ file
print("=== OCR từ file ===")
result_file = client.from_file("invoice.png", language="eng")
print(result_file.text)

# 2. Test từ URL
print("\n=== OCR từ URL ===")
result_url = client.from_url("https://iili.io/3NuHSrN.png", language="eng")
print(result_url.text)

# 3. Test từ bytes
print("\n=== OCR từ bytes ===")
with open("invoice.png", "rb") as f:
    content = f.read()
result_bytes = client.from_bytes(content, filename="invoice.png", language="eng")
print(result_bytes.text)

# 4. Test từ base64
print("\n=== OCR từ base64 ===")
with open("invoice.png", "rb") as f:
    b64_str = base64.b64encode(f.read()).decode("utf-8")
result_b64 = client.from_base64(b64_str, filename="invoice.png", language="eng")
print(result_b64.text)

