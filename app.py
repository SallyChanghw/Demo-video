from flask import Flask, render_template, request, jsonify, url_for
from video import run_segmentation
from audio import original_audio, bgm_audio
import os

app = Flask(__name__)

# homepage
@app.route("/")
def index():
    return render_template("index.html")


# Flask rule: constant >>> AAA variable >>> aaa


# upload video
# combine path
UPLOAD_VIDEO = os.path.join(app.static_folder, "uploads")
# check if file exists or not / if not >>> create
os.makedirs(UPLOAD_VIDEO, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload():
    # get the input video user uploads
    video = request.files["video"]
    filename = video.filename
    save_path = os.path.join(UPLOAD_VIDEO, filename)
    video.save(save_path)

    # URL for browser
    file_url = url_for("static", filename=f"uploads/{filename}")
    return jsonify({
        "filename": filename,
        "url": file_url
    })


# edit video
EXIST_BG = os.path.join(app.static_folder, "background")
EXIST_AD = os.path.join(app.static_folder, "audio")
OUTPUT_VIDEO = os.path.join(app.static_folder, "outputs")
# check if file exists or not / if not >>> create
os.makedirs(OUTPUT_VIDEO, exist_ok=True)

@app.route("/edit", methods=["POST"])
def edit():
    bg_value = request.form.get("bg")
    ad_value = request.form.get("ad")
    filename = request.form.get("uploaded_video")

    target_bgfile = f"{bg_value}.jpeg"
    bg_path = os.path.join(EXIST_BG, target_bgfile)
    # video path
    uploaded_file = os.path.join(UPLOAD_VIDEO, filename)
    
    # print(UPLOADED_FILE)

    if ad_value == "origin" and bg_value == "origin" :
        file_url = url_for("static", filename=f"uploads/{filename}")
        return jsonify({
            "url": file_url
        })

    else:
        if bg_value != "origin" and ad_value == "origin":
            # process video
            video_file = run_segmentation(uploaded_file, bg_path, OUTPUT_VIDEO)
            # process original audio
            final_video = original_audio(video_file, uploaded_file)

        elif bg_value == "origin" and ad_value != "origin" :
            # process audio
            target_adfile = f"{ad_value}.mp3"
            ad_path = os.path.join(EXIST_AD, target_adfile)
            # original background wiht new audio
            final_video = bgm_audio(uploaded_file, ad_path, ad_value)

        # bg != origin && ad != origin
        else:
            # process video
            video_file = run_segmentation(uploaded_file, bg_path, OUTPUT_VIDEO)
            # process audio
            target_adfile = f"{ad_value}.mp3"
            ad_path = os.path.join(EXIST_AD, target_adfile)
            final_video = bgm_audio(video_file, ad_path, ad_value)

        # relative path
        rel_path = os.path.relpath(final_video, app.static_folder)
        file_url = url_for("static", filename=rel_path)

        return jsonify({
            "url": file_url
        })


if __name__ == '__main__':
    app.run()