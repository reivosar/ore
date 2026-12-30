import java.util.Map;
import java.util.Optional;

public class Failure {
    static final Map<String, Integer> PRICES = Map.of("apple", 1200, "pear", 300);

    static Optional<Integer> taxed(String item) {
        return Optional.ofNullable(PRICES.get(item)).map(price -> price * 110 / 100);
    }

    public static void main(String[] args) {
        for (var item : new String[] {"apple", "melon"}) {
            System.out.println(taxed(item).map(String::valueOf).orElse("not found"));
        }
    }
}
