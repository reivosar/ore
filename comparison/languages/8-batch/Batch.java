import java.io.File;
import java.time.Duration;

public class Batch {
    static final Duration DAY = Duration.ofDays(1);

    public static void main(String[] args) throws InterruptedException {
        while (true) {
            for (var file : new File(".").listFiles()) {
                var age = System.currentTimeMillis() - file.lastModified();
                if (file.isFile() && age > DAY.multipliedBy(30).toMillis()) {
                    file.delete();
                }
            }
            Thread.sleep(DAY);
        }
    }
}
