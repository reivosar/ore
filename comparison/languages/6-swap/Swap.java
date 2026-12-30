public class Swap {
    interface Mail {
        String send(String text);
    }

    static class RealMail implements Mail {
        public String send(String text) {
            return "mailed " + text;
        }
    }

    static class FakeMail implements Mail {
        public String send(String text) {
            return "sent " + text;
        }
    }

    record Checkout(Mail mail) {
        String place(String item) {
            return mail.send(item);
        }
    }

    public static void main(String[] args) {
        System.out.println(new Checkout(new RealMail()).place("apple"));
        System.out.println(new Checkout(new FakeMail()).place("apple"));
    }
}
