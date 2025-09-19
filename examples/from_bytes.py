
from ocrspace import OCRSpaceClient
import os
def main(path):
    api_key = os.getenv("OCRSPACE_API_KEY", "helloworld")
    client = OCRSpaceClient(api_key=api_key)
    with open(path, "rb") as f:
        data = f.read()
    res = client.from_bytes(data, filename=path.split("/")[-1], language="eng")
    print(res.text)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python from_bytes.py path/to/image.jpg")
    else:
        main(sys.argv[1])
