package main

import (
	"fmt"
	"time"
)

func count(item string) int {
	time.Sleep(200 * time.Millisecond)
	return 3
}

func main() {
	apples := make(chan int)
	pears := make(chan int)
	go func() { apples <- count("apple") }()
	go func() { pears <- count("pear") }()
	fmt.Println(<-apples + <-pears)
}
