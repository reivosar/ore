-- The table bookings is made from the type Booking. Only what a type cannot say is written here.
create index if not exists bookings_by_start on bookings (start);
