import java.util.concurrent.Executors;

public class Together {
    static int count(String item) throws InterruptedException {
        Thread.sleep(200);
        return 3;
    }

    public static void main(String[] args) throws Exception {
        try (var threads = Executors.newVirtualThreadPerTaskExecutor()) {
            var apples = threads.submit(() -> count("apple"));
            var pears = threads.submit(() -> count("pear"));
            System.out.println(apples.get() + pears.get());
        }
    }
}
