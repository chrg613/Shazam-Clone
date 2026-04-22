import os
import json

from utils import load_audio
from spectrogram import create_spectrogram
from peaks import get_peaks
from fingerprint import generate_hashes

DATASET_PATH = "../dataset/songs/"
OUTPUT_DB = "../dataset/fingerprints.json"

def build_database():
    db = {}

    for file in os.listdir(DATASET_PATH):
        if not file.endswith(".wav"):
            continue

        song_id = file
        path = os.path.join(DATASET_PATH, file)

        print(f"Processing {song_id}")

        y, sr = load_audio(path)
        S = create_spectrogram(y)
        peaks = get_peaks(S)
        hashes = generate_hashes(peaks)

        for h, t in hashes:
            if h not in db:
                db[h] = []
            db[h].append((song_id, t))

    with open(OUTPUT_DB, "w") as f:
        json.dump(db, f)

    print("Database built successfully!")

if __name__ == "__main__":
    build_database()