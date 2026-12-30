import java.util.concurrent.atomic.AtomicLong;

public class State {
    public static void main(String[] args) {
        var counter = new AtomicLong();
        System.out.println(counter.addAndGet(3));
        System.out.println(counter.addAndGet(3));
    }
}
