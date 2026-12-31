require "csv"

def rank(amount)
  case amount
  when 1000.. then "gold"
  when 300.. then "silver"
  else "bronze"
  end
end

CSV.foreach("sales.txt", headers: true, col_sep: " ", converters: :numeric) do |row|
  puts "#{row["name"]} #{rank(row["price"] * row["count"])}"
end
