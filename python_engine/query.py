import json

from utils import load_audio
from spectrogram import create_spectrogram
from peaks import get_peaks
from fingerprint import generate_hashes

def generate_query(file_path):
    y, sr = load_audio(file_path)
    S = create_spectrogram(y)
    peaks = get_peaks(S)
    hashes = generate_hashes(peaks)

    # convert to Go-friendly format
    query = [{"value": h, "time": t} for h, t in hashes]

    with open("../dataset/query.json", "w") as f:
        json.dump(query, f)

    print("Query generated!")

if __name__ == "__main__":
    generate_query("../dataset/songs/memphis-trap-memphis-trap-wav-349366.wav")