
from ocrspace import OCRSpaceClient
import os

def main():
    api_key = os.getenv("OCRSPACE_API_KEY", "helloworld")  # replace or export OCRSPACE_API_KEY
    client = OCRSpaceClient(api_key=api_key)
    # Demo using sample image hosted by OCR.Space
    res = client.from_url("https://ocr.space/Content/Images/receipt-ocr-original.jpg", language="eng")
    print("---- OCR Result ----")
    print(res.text)

if __name__ == "__main__":
    main()
    