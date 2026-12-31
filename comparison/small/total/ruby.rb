require "csv"

rows = CSV.read("sales.txt", headers: true, col_sep: " ", converters: :numeric)
puts rows.sum { |row| row["price"] * row["count"] }
