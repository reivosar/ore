-- The table todos is made from the type Todo. Only what a type cannot say is written here.
create index if not exists todos_by_created on todos (created);
