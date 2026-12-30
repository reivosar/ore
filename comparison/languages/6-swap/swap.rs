trait Mail {
    fn send(&self, text: &str) -> String;
}

struct RealMail;

impl Mail for RealMail {
    fn send(&self, text: &str) -> String {
        format!("mailed {text}")
    }
}

struct FakeMail;

impl Mail for FakeMail {
    fn send(&self, text: &str) -> String {
        format!("sent {text}")
    }
}

struct Checkout<M: Mail> {
    mail: M,
}

impl<M: Mail> Checkout<M> {
    fn place(&self, item: &str) -> String {
        self.mail.send(item)
    }
}

fn main() {
    println!("{}", Checkout { mail: RealMail }.place("apple"));
    println!("{}", Checkout { mail: FakeMail }.place("apple"));
}
