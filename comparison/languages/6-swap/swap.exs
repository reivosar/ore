defmodule Mail do
  @callback send(text :: String.t()) :: String.t()
end

defmodule RealMail do
  @behaviour Mail
  @impl true
  def send(text), do: "mailed " <> text
end

defmodule FakeMail do
  @behaviour Mail
  @impl true
  def send(text), do: "sent " <> text
end

defmodule Shop do
  def place(item, mail), do: mail.send(item)
end

IO.puts(Shop.place("apple", RealMail))
IO.puts(Shop.place("apple", FakeMail))
