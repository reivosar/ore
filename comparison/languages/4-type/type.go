package main

import "fmt"

type Order struct {
	Name  string
	Price int
}

func (o Order) Taxed() int {
	return o.Price * 110 / 100
}

func (o Order) Discount(percent int) int {
	return o.Price * (100 - percent) / 100
}

func main() {
	apple := Order{Name: "apple", Price: 1200}
	fmt.Println(apple.Taxed())
	fmt.Println(apple.Discount(10))
	fmt.Println(apple.Price)
}
