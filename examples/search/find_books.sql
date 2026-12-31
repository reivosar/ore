-- Every way ore can be written in SQL. All of it is in comments, and a sample follows each value,
-- so a database tool can run this file as it is.
select title, price
from books
where price <= /* most */ 5000
  -- 1. a condition that is left out when nobody asks for it
  /* shelves given then { */ and shelf in /* shelves */ ('art', 'food') /* } */
  -- 2. one condition for each word, joined by "and" or "or"
  /* words given and match given then { */
  and ( /* words each(w) { */ title like /* "%$w%" */ '%tea%' /* } join match */ )
  /* } */
order by
  /* cheap_first then { */ price, /* } */
  title
