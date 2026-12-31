require "csv"

CSV.foreach("sales.txt", headers: true, col_sep: " ", converters: :numeric) do |row|
  puts row["name"] if row["price"] > 150
end
