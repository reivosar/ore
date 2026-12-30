package main

import (
	"log"
	"os"
	"time"
)

const day = 24 * time.Hour

func deleteOld() error {
	entries, err := os.ReadDir(".")
	if err != nil {
		return err
	}
	for _, entry := range entries {
		info, err := entry.Info()
		if err != nil {
			return err
		}
		if info.Mode().IsRegular() && time.Since(info.ModTime()) > 30*day {
			if err := os.Remove(entry.Name()); err != nil {
				return err
			}
		}
	}
	return nil
}

func main() {
	for {
		if err := deleteOld(); err != nil {
			log.Print(err)
		}
		time.Sleep(day)
	}
}
