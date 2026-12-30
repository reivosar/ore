{:ok, counter} = Agent.start_link(fn -> 0 end)

add = fn n ->
  Agent.get_and_update(counter, fn total -> {total + n, total + n} end)
end

IO.puts(add.(3))
IO.puts(add.(3))
