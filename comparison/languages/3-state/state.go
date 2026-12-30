package main

import (
	"fmt"
	"sync/atomic"
)

func main() {
	var counter atomic.Int64
	fmt.Println(counter.Add(3))
	fmt.Println(counter.Add(3))
}
