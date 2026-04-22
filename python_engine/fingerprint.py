def generate_hashes(peaks, fan_out=5):
    hashes = []

    for i in range(len(peaks)):
        for j in range(1, fan_out):
            if i + j < len(peaks):
                f1, t1 = peaks[i]
                f2, t2 = peaks[i + j]

                dt = t2 - t1
                if dt < 0:
                    continue

                hash_val = f"{f1}|{f2}|{dt}"
                hashes.append((hash_val, t1))

    return hashes