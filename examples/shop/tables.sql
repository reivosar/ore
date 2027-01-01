-- The tables stocks and orders are made from their types. Only what a type cannot say is written here.
create unique index if not exists stocks_by_name on stocks (name);
