import numpy as np

def get_peaks(S, amp_min=10):
    peaks = []
    rows, cols = S.shape

    for t in range(1, cols - 1):
        for f in range(1, rows - 1):
            val = S[f][t]

            if val < amp_min:
                continue

            # local maxima check
            if (
                val > S[f-1][t] and
                val > S[f+1][t] and
                val > S[f][t-1] and
                val > S[f][t+1]
            ):
                peaks.append((f, t))

    return peaks