public class Type {
    record Order(String name, int price) {
        int taxed() {
            return price * 110 / 100;
        }

        int discount(int percent) {
            return price * (100 - percent) / 100;
        }
    }

    public static void main(String[] args) {
        var apple = new Order("apple", 1200);
        System.out.println(apple.taxed());
        System.out.println(apple.discount(10));
        System.out.println(apple.price());
    }
}
