-- Seed minimal data for cart and orders verification
-- Assumes schema from 0001_initial_schema exists

-- Users (hash for 'Demo123!')
INSERT INTO usuario (usu_nombre, usu_email, usu_contraseña, usu_rol)
VALUES
  ('Cliente Demo', 'demo@buyflow.com', '$2b$12$LQv3c4yzdOOqr5rE0pFfWukHfhrZ0gX3Q1mfZPpAkYd9zOyHlI7Vu', 'cliente')
ON CONFLICT (usu_email) DO NOTHING;

-- Store
INSERT INTO tienda (tie_nombre, tie_url_api, tie_pais)
VALUES ('BuyFlow Store', 'https://api.buyflow.local', 'MX')
ON CONFLICT DO NOTHING;

-- Categories
INSERT INTO categoria_producto (cat_nombre, cat_descripcion)
VALUES ('Tecnología', 'Gadgets y computación')
ON CONFLICT DO NOTHING;

-- Products
INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Auriculares Inalámbricos', 'TechPro', 'Bluetooth 5.0 con cancelación de ruido activa', 899.00, 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&h=400&fit=crop', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Smartphone Galaxy', 'Samsung', 'Pantalla AMOLED 6.5" con carga rápida', 15999.00, 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600&h=400&fit=crop', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Laptop Gaming', 'ASUS', 'Intel i7, RTX 4060, 16GB RAM, SSD 512GB', 28999.00, 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600&h=400&fit=crop', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

-- Link products to category
INSERT INTO producto_categoria (cat_id, pro_id)
SELECT c.cat_id, p.pro_id
FROM categoria_producto c, producto p
WHERE c.cat_nombre = 'Tecnología' AND p.pro_nombre IN ('Auriculares Inalámbricos', 'Smartphone Galaxy', 'Laptop Gaming')
ON CONFLICT DO NOTHING;

-- Payment methods
INSERT INTO metodos_pago (tipo_metodo, datos_encriptados)
VALUES ('tarjeta', '****-****-****-4242')
ON CONFLICT DO NOTHING;

-- Create an order for the demo user with one item
WITH u AS (
  SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com'
), m AS (
  SELECT met_id FROM metodos_pago ORDER BY met_id LIMIT 1
), p AS (
  SELECT pro_id, pro_precio FROM producto WHERE pro_nombre = 'Auriculares Inalámbricos'
), ins_pedido AS (
  INSERT INTO pedido (usu_id, met_id, estado_pedido, direccion_envio)
  SELECT u.usu_id, m.met_id, 'procesando', 'Av. Reforma 123, CDMX'
  FROM u, m
  RETURNING ped_id
)
INSERT INTO detalles_pedido (ped_id, pro_id, cantidad, precio_unitario, comision_unitaria)
SELECT ip.ped_id, p.pro_id, 2, p.pro_precio, 0
FROM ins_pedido ip, p;

-- Example cart rows for the demo user
INSERT INTO carrito (usu_id, pro_id, cantidad)
SELECT u.usu_id, p.pro_id, 1
FROM (SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com') u,
     (SELECT pro_id FROM producto WHERE pro_nombre = 'Smartphone Galaxy') p
ON CONFLICT DO NOTHING;

INSERT INTO carrito (usu_id, pro_id, cantidad)
SELECT u.usu_id, p.pro_id, 3
FROM (SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com') u,
     (SELECT pro_id FROM producto WHERE pro_nombre = 'Laptop Gaming') p
ON CONFLICT DO NOTHING;

-- How to run:
-- 1) psql -U postgres -d SpeakUp -f backend/scripts/seed_orders.sql
-- 2) Or copy/paste into pgAdmin Query Tool connected to your DB
