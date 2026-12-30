package main

import "fmt"

type Mail interface {
	Send(text string) string
}

type RealMail struct{}

func (RealMail) Send(text string) string { return "mailed " + text }

type FakeMail struct{}

func (FakeMail) Send(text string) string { return "sent " + text }

type Checkout struct {
	mail Mail
}

func (c Checkout) Place(item string) string { return c.mail.Send(item) }

func main() {
	fmt.Println(Checkout{mail: RealMail{}}.Place("apple"))
	fmt.Println(Checkout{mail: FakeMail{}}.Place("apple"))
}
