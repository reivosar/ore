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

struct Shop<M: Mail> {
    mail: M,
}

impl<M: Mail> Shop<M> {
    fn place(&self, item: &str) -> String {
        self.mail.send(item)
    }
}

fn main() {
    println!("{}", Shop { mail: RealMail }.place("apple"));
    println!("{}", Shop { mail: FakeMail }.place("apple"));
}
