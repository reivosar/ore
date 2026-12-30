package main

import (
	"fmt"
	"log"
	"os"
)

func main() {
	entries, err := os.ReadDir(".")
	if err != nil {
		log.Fatal(err)
	}
	for _, entry := range entries {
		info, err := entry.Info()
		if err != nil {
			log.Fatal(err)
		}
		if info.Mode().IsRegular() && info.Size() > 1_000_000 {
			fmt.Println(info.Name())
		}
	}
}
