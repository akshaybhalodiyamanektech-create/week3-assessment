-- Creates the orders table. Undo: DROP TABLE orders;
CREATE TABLE orders (
    id TEXT PRIMARY KEY,
    status TEXT NOT NULL CHECK (status IN ('placed', 'shipped', 'delivered', 'cancelled')),
    total_paise INTEGER NOT NULL CHECK (total_paise >= 0)
);
