import os, subprocess, imageio_ffmpeg

def original_audio(video, audio):
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

    out = os.path.splitext(video)[0] + "__original.mp4"
    cmd = [
        ffmpeg_path,"-y",
        "-i", video,
        "-i", audio,
        "-map","0:v","-map","1:a",
        "-c:v","copy", "-c:a","aac",
        "-shortest",
        out
    ]

    # avoid frame log but keep error msgs
    subprocess.run(cmd, stdout=subprocess.DEVNULL)
    return out


def bgm_audio(video, audio, ad_name):
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

    out = f"{os.path.splitext(video)[0]}__{ad_name}.mp4"
    cmd = [
        ffmpeg_path,"-y",
        "-stream_loop","-1","-i", audio,
        "-i", video,
        "-map","1:v","-map","0:a",
        "-c:v","copy", "-c:a","aac",
        "-shortest",
        out
    ]

    # avoid frame log but keep error msgs
    subprocess.run(cmd, stdout=subprocess.DEVNULL)
    return out