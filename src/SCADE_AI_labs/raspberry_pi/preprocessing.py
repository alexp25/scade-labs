"""Audio preprocessing follows Lab 1; model input values follow Lab 2."""

import librosa
import librosa.display
import matplotlib
matplotlib.use("Agg")  # The Pi can run without a desktop/display.
import matplotlib.pyplot as plt
import numpy as np
from scipy import signal as signalpy


def load_recording(path):
    """Use the same loader as Lab 1, preserving the WAV's sample rate."""
    samples, sample_rate = librosa.load(path, sr=None)
    if samples.size == 0 or not np.isfinite(samples).all():
        raise ValueError("The recording must contain finite audio samples.")
    return samples, sample_rate


def butter_low_pass(samples, sample_rate, cutoff_freq, order, outputType):
    """The Butterworth helper from lab1.ipynb."""
    max_freq = sample_rate / 2
    cutoff_freq_norm = cutoff_freq / max_freq
    b, a = signalpy.butter(order, cutoff_freq_norm, btype="low")
    s = signalpy.lfilter(b, a, samples).astype(outputType)
    return s


def filter_recording(samples, sample_rate):
    """Apply the same filter settings as Lab 1."""
    if sample_rate <= 1200:
        raise ValueError("The 600 Hz filter needs a sample rate above 1200 Hz.")
    return butter_low_pass(samples, sample_rate, 600, 11, np.float32)


def spectrogram_db(samples):
    """Use Lab 1's librosa STFT and amplitude-to-dB calls."""
    n_fft = 8192
    hop_length = 512
    win_length = 8192
    D = librosa.stft(samples, n_fft=n_fft, hop_length=hop_length, win_length=win_length)
    S = np.abs(D)
    S_dB = librosa.amplitude_to_db(S, ref=np.max)
    return S_dB


def render_spectrogram(spectrum, sample_rate):
    """Plot as in Lab 1, returning RGB pixels instead of saving a PNG."""
    # Matplotlib expects inches: 6x4 at 100 dpi gives the intended 600x400 px.
    figure = plt.figure(figsize=(6, 4), dpi=100)
    try:
        librosa.display.specshow(spectrum, sr=sample_rate, x_axis="time", y_axis="linear")
        plt.colorbar(format="%+2.0f dB")
        plt.title("Spectrogram")
        plt.tight_layout()
        plt.ylim(0, 1000)
        figure.canvas.draw()
        return np.asarray(figure.canvas.buffer_rgba())[:, :, :3].copy()
    finally:
        plt.close(figure)


def resize_bilinear(image, size):
    """TensorFlow-style bilinear resize: half-pixel centers, no antialiasing."""
    height, width = size
    y = (np.arange(height, dtype=np.float32) + 0.5) * (image.shape[0] / height) - 0.5
    x = (np.arange(width, dtype=np.float32) + 0.5) * (image.shape[1] / width) - 0.5
    y = np.clip(y, 0, image.shape[0] - 1)
    x = np.clip(x, 0, image.shape[1] - 1)
    y0, x0 = y.astype(int), x.astype(int)
    y1 = np.minimum(y0 + 1, image.shape[0] - 1)
    x1 = np.minimum(x0 + 1, image.shape[1] - 1)
    wy, wx = (y - y0).astype(np.float32)[:, None], (x - x0).astype(np.float32)[None, :]
    top = image[y0[:, None], x0].astype(np.float32)
    top += (image[y0[:, None], x1] - top) * wx
    bottom = image[y1[:, None], x0].astype(np.float32)
    bottom += (image[y1[:, None], x1] - bottom) * wx
    return top + (bottom - top) * wy


def prepare_model_input(rgb_image, model_config):
    """Match Lab 2's PNG grayscale decoding, resizing and model normalization."""
    # libpng's integer BT.601 conversion, as used by TensorFlow decode_png.
    rgb = rgb_image.astype(np.uint32)
    gray = ((rgb[..., 0] * 9797 + rgb[..., 1] * 19234 + rgb[..., 2] * 3737) >> 15)
    gray = resize_bilinear(gray, model_config["shape"][:2]) / np.float32(255)
    if model_config["preprocessing"] == "resnet":
        # prepare_resnet_input: grayscale [0,1] -> RGB [0,255] -> BGR means.
        image = np.repeat((gray * np.float32(255))[..., None], 3, axis=2)
        image -= np.array([103.939, 116.779, 123.68], dtype=np.float32)
    else:
        image = gray[..., None]
    return np.ascontiguousarray(image, dtype=np.float32)
