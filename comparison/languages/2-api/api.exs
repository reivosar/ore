Mix.install([:bandit])

defmodule Api do
  use Plug.Router

  plug :match
  plug :dispatch

  get "/big" do
    send_resp(conn, 200, Enum.join(big(), "\n"))
  end

  match _ do
    send_resp(conn, 404, "not found")
  end

  defp big do
    File.ls!()
    |> Enum.filter(fn name ->
      info = File.stat!(name)
      info.type == :regular and info.size > 1_000_000
    end)
    |> Enum.sort()
  end
end

{:ok, _} = Bandit.start_link(plug: Api, ip: {127, 0, 0, 1}, port: 8104)
Process.sleep(:infinity)
