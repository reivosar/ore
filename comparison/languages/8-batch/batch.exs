defmodule Batch do
  @day 24 * 60 * 60

  def run do
    for file <- File.ls!(), old?(File.stat!(file, time: :posix)), do: File.rm!(file)
    Process.sleep(@day * 1000)
    run()
  end

  defp old?(info) do
    info.type == :regular and System.os_time(:second) - info.mtime > 30 * @day
  end
end

Batch.run()
