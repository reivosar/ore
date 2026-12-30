defmodule Order do
  defstruct [:name, :price]

  def taxed(order), do: div(order.price * 110, 100)
  def discount(order, percent), do: div(order.price * (100 - percent), 100)
end

defmodule Main do
  def run do
    apple = struct(Order, name: "apple", price: 1200)
    IO.puts(Order.taxed(apple))
    IO.puts(Order.discount(apple, 10))
    IO.puts(apple.price)
  end
end

Main.run()
