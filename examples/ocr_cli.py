
"""Simple CLI for quick OCR tasks"""
import argparse, os
from ocrspace import OCRSpaceClient

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--file", help="local file path")
    p.add_argument("--url", help="image URL")
    p.add_argument("--base64", help="image as base64 string or data URL")
    p.add_argument("--key", help="OCR.Space API key (or set OCRSPACE_API_KEY env var)")
    args = p.parse_args()

    api_key = args.key or os.getenv("OCRSPACE_API_KEY")
    if not api_key:
        print("API key required. Set OCRSPACE_API_KEY or pass --key")
        return

    client = OCRSpaceClient(api_key=api_key)
    if args.file:
        res = client.from_file(args.file, language="eng")
    elif args.url:
        res = client.from_url(args.url, language="eng")
    elif args.base64:
        res = client.from_base64(args.base64, filename="upload.jpg", language="eng")
    else:
        print("Provide --file, --url or --base64")
        return
    print(res.text)

if __name__ == "__main__":
    main()
