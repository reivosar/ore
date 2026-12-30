package main

import "fmt"

type Mail interface {
	Send(text string) string
}

type RealMail struct{}

func (RealMail) Send(text string) string { return "mailed " + text }

type FakeMail struct{}

func (FakeMail) Send(text string) string { return "sent " + text }

type Shop struct {
	mail Mail
}

func (c Shop) Place(item string) string { return c.mail.Send(item) }

func main() {
	fmt.Println(Shop{mail: RealMail{}}.Place("apple"))
	fmt.Println(Shop{mail: FakeMail{}}.Place("apple"))
}
