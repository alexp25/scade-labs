"""Independent Lab 3 preprocessing, preserving the Lab 1/2 tensor contract."""

def make_spectrogram(path):
    import librosa
    import librosa.display
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from scipy.signal import butter, lfilter

    audio, rate = librosa.load(path, sr=None, mono=True)
    if not audio.size or not np.isfinite(audio).all():
        raise ValueError("The WAV must contain finite samples.")
    if rate <= 1200:
        raise ValueError("The 600 Hz low-pass filter needs a rate above 1200 Hz.")
    duration = len(audio) / rate
    numerator, denominator = butter(11, 600 / (rate / 2), btype="low")
    filtered = lfilter(numerator, denominator, audio).astype(np.float32)
    if not np.isfinite(filtered).all():
        raise ValueError("The inherited direct-form filter produced invalid samples.")
    del audio
    transform = librosa.stft(filtered, n_fft=8192, hop_length=512, win_length=8192)
    del filtered
    db = librosa.amplitude_to_db(np.abs(transform), ref=np.max)
    del transform
    fig = plt.figure(figsize=(6, 4), dpi=100)
    try:
        # Preserve Lab 1/2's plot defaults, including its time-axis convention.
        librosa.display.specshow(db, sr=rate, x_axis="time", y_axis="linear")
        plt.colorbar(format="%+2.0f dB")
        plt.title("Spectrogram")
        plt.tight_layout()
        plt.ylim(0, 1000)
        fig.canvas.draw()
        pixels = np.array(fig.canvas.buffer_rgba())[:, :, :3].copy()
    finally:
        plt.close(fig)
    return pixels, duration, rate


def make_input(pixels, channels):
    """Integer grayscale, half-pixel bilinear resize, then model scaling."""
    import numpy as np

    rgb = pixels.astype(np.uint32)
    gray = (rgb @ np.array([9797, 19234, 3737], dtype=np.uint32)) >> 15
    positions = [np.clip((np.arange(64, dtype=np.float32) + 0.5) * length / 64 - 0.5,
                         0, length - 1) for length in gray.shape]
    yy, xx = np.meshgrid(*positions, indexing="ij")
    y0, x0 = yy.astype(int), xx.astype(int)
    y1 = np.minimum(y0 + 1, gray.shape[0] - 1)
    x1 = np.minimum(x0 + 1, gray.shape[1] - 1)
    dy, dx = yy - y0, xx - x0
    # Explicit float32 interpolation follows the notebook image pipeline.
    dx, dy = dx.astype(np.float32), dy.astype(np.float32)
    top = gray[y0, x0].astype(np.float32)
    top += (gray[y0, x1].astype(np.float32) - top) * dx
    bottom = gray[y1, x0].astype(np.float32)
    bottom += (gray[y1, x1].astype(np.float32) - bottom) * dx
    small = (top + (bottom - top) * dy) / np.float32(255)
    tensor = small[:, :, None]
    if channels == 3:
        tensor = np.repeat(tensor * np.float32(255), 3, axis=2)
        tensor -= np.array([103.939, 116.779, 123.68], dtype=np.float32)
    elif channels != 1:
        raise ValueError("Expected one CNN channel or three ResNet channels.")
    if not np.isfinite(tensor).all():
        raise ValueError("Invalid model input.")
    return np.ascontiguousarray(tensor, dtype=np.float32)
