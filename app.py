from flask import Flask, render_template, request
import os
from gtts import gTTS
from moviepy.editor import *

app = Flask(__name__)

# Tạo folder nếu chưa có
os.makedirs("static/audios", exist_ok=True)
os.makedirs("static/videos", exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    text = request.form.get("text")

    # Tạo audio
    audio_path = "static/audios/audio.mp3"
    tts = gTTS(text=text, lang='vi')
    tts.save(audio_path)

    # Tạo video từ ảnh + audio
    image_path = "static/images/sample.jpg"  # bạn để 1 ảnh sẵn ở đây
    video_path = "static/videos/output.mp4"

    audio = AudioFileClip(audio_path)
    image = ImageClip(image_path).set_duration(audio.duration)
    image = image.set_audio(audio)

    image.write_videofile(video_path, fps=24)

    return render_template("index.html", video=video_path)

if __name__ == "__main__":
    app.run(debug=True)