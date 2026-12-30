package main

import (
	"errors"
	"fmt"
)

var prices = map[string]int{"apple": 1200, "pear": 300}

var errNotFound = errors.New("not found")

func find(item string) (int, error) {
	price, ok := prices[item]
	if !ok {
		return 0, errNotFound
	}
	return price, nil
}

func taxed(item string) (int, error) {
	price, err := find(item)
	if err != nil {
		return 0, err
	}
	return price * 110 / 100, nil
}

func main() {
	for _, item := range []string{"apple", "melon"} {
		price, err := taxed(item)
		if err != nil {
			fmt.Println(err)
			continue
		}
		fmt.Println(price)
	}
}
