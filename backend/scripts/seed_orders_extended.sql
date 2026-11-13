-- Extended seed data with more products and real images for cart and orders verification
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
VALUES 
  ('Tecnología', 'Gadgets y computación'),
  ('Hogar', 'Artículos para el hogar'),
  ('Deportes', 'Equipo deportivo y fitness'),
  ('Moda', 'Ropa y accesorios')
ON CONFLICT DO NOTHING;

-- Products with real images (same as HomeScreen)
INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'iPhone 15 Pro', 'Apple', 'El último iPhone con chip A17 Pro y cámara de 48MP.', 1099.00, 'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'MacBook Air M2', 'Apple', 'Laptop ultradelgada con chip M2 y batería de larga duración.', 1199.00, 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'AirPods Pro', 'Apple', 'Audífonos inalámbricos con cancelación de ruido activa.', 249.00, 'https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'iPad Pro 12.9"', 'Apple', 'Tablet profesional con pantalla Liquid Retina XDR.', 1099.00, 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Apple Watch Series 9', 'Apple', 'Smartwatch avanzado con monitoreo de salud completo.', 399.00, 'https://images.unsplash.com/photo-1579586337278-3f436f25d4d0?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Nike Air Max 90', 'Nike', 'Zapatillas clásicas con amortiguación Air Max visible.', 120.00, 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Samsung 55" QLED TV', 'Samsung', 'Televisor 4K con tecnología QLED y HDR10+.', 799.00, 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Sony WH-1000XM4', 'Sony', 'Audífonos inalámbricos premium con cancelación de ruido.', 349.00, 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Gaming Chair Pro', 'DXRacer', 'Silla gamer ergonómica con soporte lumbar ajustable.', 299.00, 'https://images.unsplash.com/photo-1586953208448-b95a79798f07?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Mechanical Keyboard', 'Corsair', 'Teclado mecánico RGB con switches Cherry MX.', 159.00, 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Wireless Mouse', 'Logitech', 'Mouse inalámbrico de precisión para gaming y trabajo.', 79.00, 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, 'Smart Home Hub', 'Amazon', 'Centro de control inteligente para el hogar conectado.', 199.00, 'https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=600&h=400&fit=crop&crop=center', TRUE
FROM tienda t WHERE t.tie_nombre = 'BuyFlow Store'
ON CONFLICT DO NOTHING;

-- Link products to categories
INSERT INTO producto_categoria (cat_id, pro_id)
SELECT c.cat_id, p.pro_id
FROM categoria_producto c, producto p
WHERE c.cat_nombre = 'Tecnología' 
  AND p.pro_nombre IN ('iPhone 15 Pro', 'MacBook Air M2', 'AirPods Pro', 'iPad Pro 12.9"', 'Apple Watch Series 9', 
                       'Samsung 55" QLED TV', 'Sony WH-1000XM4', 'Gaming Chair Pro', 'Mechanical Keyboard', 
                       'Wireless Mouse', 'Smart Home Hub')
ON CONFLICT DO NOTHING;

INSERT INTO producto_categoria (cat_id, pro_id)
SELECT c.cat_id, p.pro_id
FROM categoria_producto c, producto p
WHERE c.cat_nombre = 'Deportes' AND p.pro_nombre = 'Nike Air Max 90'
ON CONFLICT DO NOTHING;

-- Payment methods
INSERT INTO metodos_pago (tipo_metodo, datos_encriptados)
VALUES ('tarjeta', '****-****-****-4242')
ON CONFLICT DO NOTHING;

-- Create an order for the demo user with multiple items
WITH u AS (
  SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com'
), m AS (
  SELECT met_id FROM metodos_pago ORDER BY met_id LIMIT 1
), p1 AS (
  SELECT pro_id, pro_precio FROM producto WHERE pro_nombre = 'AirPods Pro'
), p2 AS (
  SELECT pro_id, pro_precio FROM producto WHERE pro_nombre = 'Wireless Mouse'
), ins_pedido AS (
  INSERT INTO pedido (usu_id, met_id, estado_pedido, direccion_envio)
  SELECT u.usu_id, m.met_id, 'pending', 'Av. Reforma 123, CDMX'
  FROM u, m
  RETURNING ped_id
)
-- Insert multiple items for the order
INSERT INTO detalles_pedido (ped_id, pro_id, cantidad, precio_unitario, comision_unitaria)
SELECT ip.ped_id, p1.pro_id, 1, p1.pro_precio, 0
FROM ins_pedido ip, p1
UNION ALL
SELECT ip.ped_id, p2.pro_id, 2, p2.pro_precio, 0
FROM ins_pedido ip, p2;

-- Example cart items for the demo user
INSERT INTO carrito (usu_id, pro_id, cantidad)
SELECT u.usu_id, p.pro_id, 1
FROM (SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com') u,
     (SELECT pro_id FROM producto WHERE pro_nombre = 'iPhone 15 Pro') p
ON CONFLICT DO NOTHING;

INSERT INTO carrito (usu_id, pro_id, cantidad)
SELECT u.usu_id, p.pro_id, 1
FROM (SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com') u,
     (SELECT pro_id FROM producto WHERE pro_nombre = 'MacBook Air M2') p
ON CONFLICT DO NOTHING;

-- How to run:
-- 1) psql -U postgres -d SpeakUp -f backend/scripts/seed_orders_extended.sql
-- 2) Or copy/paste into pgAdmin Query Tool connected to your DB