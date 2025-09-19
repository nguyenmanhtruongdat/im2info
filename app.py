from flask import Flask, request, render_template_string
from ocrspace import OCRSpaceClient

app = Flask(__name__)
client = OCRSpaceClient(api_key="K88888895688957")  # Thay bằng API key của bạn

LANGUAGES = [
    ("eng", "English"), ("vnm", "Vietnamese"), ("spa", "Spanish"), ("fre", "French"),
    ("ger", "German"), ("jpn", "Japanese"), ("kor", "Korean"), ("auto", "Auto Detect"),
    # ... thêm các ngôn ngữ khác nếu muốn ...
]

HTML = """
<!doctype html>
<title>OCR Web Demo</title>
<h2>Trích xuất văn bản từ hình ảnh hoặc URL</h2>
<form method=post enctype=multipart/form-data>
  Ảnh: <input type=file name=image><br>
  Hoặc URL ảnh: <input type=text name=url><br>
  Ngôn ngữ: <select name=language>
    {% for code, name in languages %}
      <option value="{{ code }}">{{ name }}</option>
    {% endfor %}
  </select><br>
  Engine: <select name=engine>
    <option value="1">1</option>
    <option value="2">2</option>
  </select><br>
  <label><input type=checkbox name=isOverlayRequired> Overlay</label>
  <label><input type=checkbox name=detectOrientation> Detect Orientation</label>
  <label><input type=checkbox name=scale> Scale</label>
  <label><input type=checkbox name=isTable> Table</label>
  <input type=submit value="Trích xuất">
</form>
{% if text %}
<h3>Kết quả OCR:</h3>
<pre>{{ text }}</pre>
{% endif %}
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    import tempfile
    text = None
    if request.method == 'POST':
        language = request.form.get('language', 'vnm')
        engine = int(request.form.get('engine', 2))
        isOverlayRequired = bool(request.form.get('isOverlayRequired'))
        detectOrientation = bool(request.form.get('detectOrientation'))
        scale = bool(request.form.get('scale'))
        isTable = bool(request.form.get('isTable'))
        url = request.form.get('url', '').strip()
        file = request.files.get('image')

        kwargs = {
            "language": language,
            "isOverlayRequired": isOverlayRequired,
            "detectOrientation": detectOrientation,
            "scale": scale,
            "isTable": isTable,
        }

        try:
            if file and file.filename:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
                    file.save(tmp.name)
                    result = client.from_file(tmp.name, language=language, OCREngine=2)
            elif url:
                    result = client.from_url(url, language=language)
            else:
                text = "Vui lòng upload ảnh hoặc nhập URL!"
                result = None

            if result:
                text = result.text
        except Exception as e:
            text = f"Lỗi: {e}"

    return render_template_string(HTML, text=text, languages=LANGUAGES)

if __name__ == '__main__':
    app.run(debug=True)