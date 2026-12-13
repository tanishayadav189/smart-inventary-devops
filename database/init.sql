CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    quantity INTEGER NOT NULL
);

INSERT INTO products (name, quantity)
VALUES
('Laptop', 10),
('Keyboard', 25),
('Mouse', 40);