defmodule Stock do
  def count(_item) do
    Process.sleep(200)
    3
  end
end

apples = Task.async(fn -> Stock.count("apple") end)
pears = Task.async(fn -> Stock.count("pear") end)
IO.puts(Task.await(apples) + Task.await(pears))
