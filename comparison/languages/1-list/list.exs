File.ls!()
|> Enum.filter(fn name ->
  info = File.stat!(name)
  info.type == :regular and info.size > 1_000_000
end)
|> Enum.sort()
|> Enum.each(&IO.puts/1)
