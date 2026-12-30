import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class List {
    public static void main(String[] args) throws IOException {
        try (var files = Files.list(Path.of("."))) {
            files.filter(file -> Files.isRegularFile(file) && file.toFile().length() > 1_000_000)
                .map(file -> file.getFileName().toString())
                .sorted()
                .forEach(System.out::println);
        }
    }
}
