import librpython builddb.pyosa
import numpy as np

def create_spectrogram(y):
    S = np.abs(librosa.stft(y))
    return S