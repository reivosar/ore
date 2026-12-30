import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.stream.Collectors;

public class Api {
    static String big() throws IOException {
        try (var files = Files.list(Path.of("."))) {
            return files.filter(file -> Files.isRegularFile(file) && file.toFile().length() > 1_000_000)
                .map(file -> file.getFileName().toString())
                .sorted()
                .collect(Collectors.joining("\n"));
        }
    }

    public static void main(String[] args) throws IOException {
        var server = HttpServer.create(new InetSocketAddress("127.0.0.1", 8105), 0);
        server.createContext("/big", exchange -> {
            var body = big().getBytes();
            exchange.sendResponseHeaders(200, body.length);
            try (var out = exchange.getResponseBody()) {
                out.write(body);
            }
        });
        server.start();
    }
}
