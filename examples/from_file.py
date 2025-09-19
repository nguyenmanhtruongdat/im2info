
from ocrspace import OCRSpaceClient
import sys, os
def main(path):
    api_key = os.getenv("OCRSPACE_API_KEY", "helloworld")
    client = OCRSpaceClient(api_key=api_key)
    res = client.from_file(path, language="eng")
    print(res.text)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python from_file.py path/to/image.jpg")
    else:
        main(sys.argv[1])
