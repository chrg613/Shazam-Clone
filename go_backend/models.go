package main

type Match struct {
    SongID string `json:"song_id"`
    Time   int    `json:"time"`
}

type Hash struct {
    Value string
    Time  int
}