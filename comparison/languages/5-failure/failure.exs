defmodule Shop do
  @prices %{"apple" => 1200, "pear" => 300}

  def taxed(item) do
    with {:ok, price} <- Map.fetch(@prices, item) do
      {:ok, div(price * 110, 100)}
    end
  end
end

for item <- ["apple", "melon"] do
  case Shop.taxed(item) do
    {:ok, price} -> IO.puts(price)
    :error -> IO.puts("not found")
  end
end
