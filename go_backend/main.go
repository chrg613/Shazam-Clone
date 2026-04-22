package main

import (
    "encoding/json"
    "fmt"
    "os"
)

func loadQuery(path string) []Hash {
    file, _ := os.ReadFile(path)

    var raw []map[string]interface{}
    json.Unmarshal(file, &raw)

    var hashes []Hash

    for _, r := range raw {
        hashes = append(hashes, Hash{
            Value: r["value"].(string),
            Time:  int(r["time"].(float64)),
        })
    }

    return hashes
}

func main() {
    err := LoadDatabase("../dataset/fingerprints.json")
    if err != nil {
        panic(err)
    }

    fmt.Println("DB loaded")

    query := loadQuery("../dataset/query.json")

    result := MatchHashes(query)

    fmt.Println("Match:", result)
}