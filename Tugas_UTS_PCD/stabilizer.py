import cv2
import numpy as np
import math
from scipy.ndimage import gaussian_filter1d

def stabilize_video(input_path, output_path,
                    max_corners=300,
                    quality_level=0.01,
                    min_distance=20,
                    smoothing_sigma=10):
    """
    Fungsi untuk menstabilkan video menggunakan metode Optical Flow dan Gaussian smoothing.
    Menghasilkan video dengan tampilan sebelum dan sesudah stabilisasi berdampingan.
    """
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        raise RuntimeError("Gagal membuka file video.")

    n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30

    ret, prev = cap.read()
    if not ret:
        raise RuntimeError("Gagal membaca frame pertama.")
    prev_gray = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)

    transforms = np.zeros((n_frames - 1, 3), np.float32)

    # hitung transform antar-frame
    for i in range(n_frames - 2):
        success, curr = cap.read()
        if not success:
            break
        curr_gray = cv2.cvtColor(curr, cv2.COLOR_BGR2GRAY)
        prev_pts = cv2.goodFeaturesToTrack(prev_gray, maxCorners=max_corners,
                                           qualityLevel=quality_level,
                                           minDistance=min_distance)
        if prev_pts is None:
            transforms[i] = [0, 0, 0]
            continue
        curr_pts, status, _ = cv2.calcOpticalFlowPyrLK(prev_gray, curr_gray, prev_pts, None)
        valid_idx = np.where(status == 1)[0]
        if len(valid_idx) < 4:
            transforms[i] = [0, 0, 0]
            continue
        prev_pts = prev_pts[valid_idx]
        curr_pts = curr_pts[valid_idx]
        m, _ = cv2.estimateAffinePartial2D(prev_pts, curr_pts)
        if m is None:
            transforms[i] = [0, 0, 0]
            continue
        dx = m[0, 2]
        dy = m[1, 2]
        da = math.atan2(m[1, 0], m[0, 0])
        transforms[i] = [dx, dy, da]
        prev_gray = curr_gray

    # smoothing
    trajectory = np.cumsum(transforms, axis=0)
    smoothed = np.copy(trajectory)
    for i in range(3):
        smoothed[:, i] = gaussian_filter1d(trajectory[:, i], smoothing_sigma)
    transforms_smooth = transforms + (smoothed - trajectory)

    # tulis output
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (w*2, h))

    _, frame = cap.read()
    for i in range(n_frames - 2):
        success, frame = cap.read()
        if not success:
            break
        dx, dy, da = transforms_smooth[i]
        m = np.array([[math.cos(da), -math.sin(da), dx],
                      [math.sin(da),  math.cos(da), dy]])
        stabilized = cv2.warpAffine(frame, m, (w, h))
        combined = np.hstack((frame, stabilized))
        out.write(combined)

    cap.release()
    out.release()
    return output_path
