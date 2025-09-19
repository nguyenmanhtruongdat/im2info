
from ocrspace import OCRSpaceClient
import base64, os, sys
def main(path):
    api_key = os.getenv("OCRSPACE_API_KEY", "helloworld")
    client = OCRSpaceClient(api_key=api_key)
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    res = client.from_base64(b64, filename=path.split("/")[-1], language="eng")
    print(res.text)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python from_base64.py path/to/image.jpg")
    else:
        main(sys.argv[1])
