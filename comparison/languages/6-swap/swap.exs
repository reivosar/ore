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

defmodule Checkout do
  def place(item, mail), do: mail.send(item)
end

IO.puts(Checkout.place("apple", RealMail))
IO.puts(Checkout.place("apple", FakeMail))
