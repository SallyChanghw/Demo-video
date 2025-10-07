import os
import cv2, numpy as np
from mediapipe.python.solutions.selfie_segmentation import SelfieSegmentation

def run_segmentation(input_video, input_bg, output_path):
    THRESHOLD = 0.08 # 0.08~0.15

    # read input
    video_name = os.path.splitext(os.path.basename(input_video))[0]
    bg_name = os.path.splitext(os.path.basename(input_bg))[0]

    # output video setting
    output_file = f"{video_name}__{bg_name}.mp4"
    output_video = os.path.join(output_path, output_file)

    # open video
    video = cv2.VideoCapture(input_video)

    if not video.isOpened():
        raise RuntimeError("Can not open video")
    
    fps = video.get(cv2.CAP_PROP_FPS) or 30.0
    w = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # output
    # avc1 >>> H.264
    out = cv2.VideoWriter(output_video, cv2.VideoWriter_fourcc(*"avc1"), fps, (w, h))
    if not out.isOpened():
        raise RuntimeError(...)
    
    # read img & resize
    bg = cv2.imread(input_bg, cv2.IMREAD_COLOR)
    bg = cv2.resize(bg, (w, h), interpolation=cv2.INTER_AREA)

    # Mediapipe (selection=0 close / selection=1 far)
    seg = SelfieSegmentation(model_selection=1)

    # process video
    while True:
        success, frame = video.read() # tuple
        if not success or frame is None:
            break

        # people mask
        res  = seg.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        mask = res.segmentation_mask.astype(np.float32)  # 0~1(0 -> background, 1 -> people)

        # edge
        mask = np.clip((mask - THRESHOLD) / (1 - THRESHOLD), 0.0, 1.0)

        # Merge：people=frame*mask；background=bg*(1-mask)
        mask3 = np.dstack([mask]*3)
        comp  = (frame*mask3 + bg*(1-mask3)).astype(np.uint8)
        out.write(comp)

    video.release()
    out.release()
    print("Completed：", output_video)
    return output_video