package main

import "fmt"

func MatchHashes(queryHashes []Hash) string {
    offsetCount := make(map[string]int)

    for _, h := range queryHashes {
        matches, exists := DB[h.Value]
        if !exists {
            continue
        }

        for _, m := range matches {
            offset := m.Time - h.Time
            key := fmt.Sprintf("%s:%d", m.SongID, offset)
            offsetCount[key]++
        }
    }

    bestSong := ""
    maxCount := 0

    for key, count := range offsetCount {
        if count > maxCount {
            maxCount = count
            bestSong = key
        }
    }

    return bestSong
}