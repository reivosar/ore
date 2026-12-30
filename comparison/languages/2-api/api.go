package main

import (
	"fmt"
	"log"
	"net/http"
	"os"
	"strings"
)

func big() ([]string, error) {
	entries, err := os.ReadDir(".")
	if err != nil {
		return nil, err
	}
	var names []string
	for _, entry := range entries {
		info, err := entry.Info()
		if err != nil {
			return nil, err
		}
		if info.Mode().IsRegular() && info.Size() > 1_000_000 {
			names = append(names, info.Name())
		}
	}
	return names, nil
}

func main() {
	http.HandleFunc("/big", func(w http.ResponseWriter, r *http.Request) {
		names, err := big()
		if err != nil {
			http.Error(w, "server error", http.StatusInternalServerError)
			return
		}
		fmt.Fprint(w, strings.Join(names, "\n"))
	})
	log.Fatal(http.ListenAndServe("127.0.0.1:8102", nil))
}
