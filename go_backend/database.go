package main

import (
    "encoding/json"
    "os"
)

var DB map[string][]Match

func LoadDatabase(path string) error {
    file, err := os.ReadFile(path)
    if err != nil {
        return err
    }

    return json.Unmarshal(file, &DB)
}