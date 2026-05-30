from io import BytesIO
from flask import Flask, send_file
from PIL import Image

app = Flask(__name__)

@app.route("/get-image")
def get_image():
    width = 300
    height = 100
    image = Image.new("RGB", (width, height), color="white")
    img_io = BytesIO()
    image.save(img_io, "PNG")
    img_io.seek(0)

    return send_file(img_io, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)