create table if not exists stocks (id integer primary key, name text, count integer);
create table if not exists orders (id text primary key, item text, amount integer, created text);
