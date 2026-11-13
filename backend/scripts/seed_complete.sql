-- SCRIPT COMPLETO CON TODOS LOS PRODUCTOS PARA BUYFLOW
-- Ejecutar: psql -U postgres -d SpeakUp -f backend/scripts/seed_complete.sql

-- Limpiar datos existentes (opcional)
-- DELETE FROM carrito WHERE TRUE;
-- DELETE FROM detalles_pedido WHERE TRUE;
-- DELETE FROM pedido WHERE TRUE;
-- DELETE FROM producto_categoria WHERE TRUE;
-- DELETE FROM producto WHERE TRUE;
-- DELETE FROM categoria_producto WHERE TRUE;
-- DELETE FROM tienda WHERE TRUE;
-- DELETE FROM usuario WHERE usu_email = 'demo@buyflow.com';

-- Usuario demo (hash for 'Demo123!')
INSERT INTO usuario (usu_nombre, usu_email, usu_contraseña, usu_rol)
VALUES ('Cliente Demo', 'demo@buyflow.com', '$2b$12$LQv3c4yzdOOqr5rE0pFfWukHfhrZ0gX3Q1mfZPpAkYd9zOyHlI7Vu', 'cliente')
ON CONFLICT (usu_email) DO NOTHING;

-- Tienda principal
INSERT INTO tienda (tie_nombre, tie_url_api, tie_pais)
VALUES ('BuyFlow Store', 'https://api.buyflow.local', 'MX')
ON CONFLICT DO NOTHING;

-- Categorías
INSERT INTO categoria_producto (cat_nombre, cat_descripcion) VALUES 
  ('Tecnología', 'Dispositivos electrónicos y gadgets'),
  ('Computación', 'Laptops, PCs y accesorios'),
  ('Móviles', 'Smartphones y tablets'),
  ('Audio', 'Auriculares y sistemas de sonido'),
  ('Gaming', 'Consolas y accesorios gaming'),
  ('Hogar', 'Artículos para el hogar inteligente'),
  ('Deportes', 'Equipo deportivo y fitness'),
  ('Accesorios', 'Cables, fundas y más')
ON CONFLICT DO NOTHING;

-- TODOS LOS PRODUCTOS CON IMÁGENES REALES Y CONSISTENTES
WITH tienda_data AS (
  SELECT tie_id FROM tienda WHERE tie_nombre = 'BuyFlow Store' LIMIT 1
)
INSERT INTO producto (tie_id, pro_nombre, pro_marca, pro_descripcion, pro_precio, pro_imagen_url, pro_disponible)
SELECT t.tie_id, producto_data.nombre, producto_data.marca, producto_data.descripcion, producto_data.precio, producto_data.imagen, TRUE
FROM tienda_data t,
(VALUES
  -- SMARTPHONES & TABLETS
  ('iPhone 15 Pro Max', 'Apple', 'El iPhone más avanzado con titanio, chip A17 Pro y cámara de 48MP con zoom óptico 5x.', 1299.00, 'https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=600&h=400&fit=crop&crop=center'),
  ('iPhone 15 Pro', 'Apple', 'iPhone Pro con chip A17 Pro, cámara de 48MP y construcción en titanio premium.', 1099.00, 'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600&h=400&fit=crop&crop=center'),
  ('iPhone 15', 'Apple', 'iPhone con Dynamic Island, cámara principal de 48MP y conector USB-C.', 899.00, 'https://images.unsplash.com/photo-1556656793-08538906a9f8?w=600&h=400&fit=crop&crop=center'),
  ('Samsung Galaxy S24 Ultra', 'Samsung', 'Smartphone flagship con S Pen integrado, cámara de 200MP y pantalla de 6.8".', 1199.00, 'https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600&h=400&fit=crop&crop=center'),
  ('Samsung Galaxy S24+', 'Samsung', 'Galaxy premium con pantalla de 6.7", cámara triple y batería de larga duración.', 999.00, 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600&h=400&fit=crop&crop=center'),
  ('Google Pixel 8 Pro', 'Google', 'Smartphone con IA avanzada, cámara computacional y Android puro.', 999.00, 'https://images.unsplash.com/photo-1598300042247-d088f8ab3a91?w=600&h=400&fit=crop&crop=center'),
  ('iPad Pro 12.9"', 'Apple', 'Tablet profesional con chip M2, pantalla Liquid Retina XDR y compatibilidad con Apple Pencil.', 1099.00, 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=600&h=400&fit=crop&crop=center'),
  ('iPad Air', 'Apple', 'Tablet versátil con chip M1, pantalla de 10.9" y soporte para Apple Pencil de 2da generación.', 599.00, 'https://images.unsplash.com/photo-1561154464-82e9adf32764?w=600&h=400&fit=crop&crop=center'),
  ('Samsung Galaxy Tab S9', 'Samsung', 'Tablet Android premium con S Pen incluido y pantalla AMOLED de 11".', 799.00, 'https://images.unsplash.com/photo-1542751371-adc38448a05e?w=600&h=400&fit=crop&crop=center'),
  
  -- LAPTOPS & COMPUTACIÓN
  ('MacBook Pro 16"', 'Apple', 'Laptop profesional con chip M3 Pro, pantalla Liquid Retina XDR de 16" y batería de hasta 22 horas.', 2499.00, 'https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=600&h=400&fit=crop&crop=center'),
  ('MacBook Pro 14"', 'Apple', 'MacBook Pro compacto con chip M3, pantalla de 14" y rendimiento profesional.', 1999.00, 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&h=400&fit=crop&crop=center'),
  ('MacBook Air M2', 'Apple', 'Laptop ultradelgada con chip M2, diseño renovado y batería de hasta 18 horas.', 1199.00, 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600&h=400&fit=crop&crop=center'),
  ('Dell XPS 13', 'Dell', 'Ultrabook premium con procesador Intel i7, pantalla InfinityEdge y construcción en aluminio.', 1299.00, 'https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600&h=400&fit=crop&crop=center'),
  ('HP Spectre x360', 'HP', 'Laptop convertible 2-en-1 con pantalla táctil OLED y procesador Intel de 12va generación.', 1399.00, 'https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?w=600&h=400&fit=crop&crop=center'),
  ('Lenovo ThinkPad X1', 'Lenovo', 'Laptop empresarial con teclado legendario, seguridad empresarial y durabilidad militar.', 1599.00, 'https://images.unsplash.com/photo-1587614387166-82d3d948fc4e?w=600&h=400&fit=crop&crop=center'),
  ('ASUS ROG Strix G15', 'ASUS', 'Laptop gaming con RTX 4060, AMD Ryzen 7 y pantalla de 144Hz para gaming competitivo.', 1799.00, 'https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=600&h=400&fit=crop&crop=center'),
  
  -- AUDIO Y ACCESORIOS
  ('AirPods Pro 2', 'Apple', 'Auriculares inalámbricos con cancelación activa de ruido, audio espacial y estuche MagSafe.', 249.00, 'https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=600&h=400&fit=crop&crop=center'),
  ('AirPods Max', 'Apple', 'Auriculares over-ear premium con cancelación de ruido y audio de alta fidelidad.', 549.00, 'https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=600&h=400&fit=crop&crop=center'),
  ('Sony WH-1000XM5', 'Sony', 'Auriculares inalámbricos premium con la mejor cancelación de ruido del mercado.', 399.00, 'https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600&h=400&fit=crop&crop=center'),
  ('Sony WH-1000XM4', 'Sony', 'Auriculares inalámbricos con excelente cancelación de ruido y 30 horas de batería.', 349.00, 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&h=400&fit=crop&crop=center'),
  ('Bose QuietComfort 45', 'Bose', 'Auriculares con cancelación de ruido líder en la industria y comodidad excepcional.', 329.00, 'https://images.unsplash.com/photo-1583394838336-acd977736f90?w=600&h=400&fit=crop&crop=center'),
  ('Beats Studio3', 'Beats', 'Auriculares inalámbricos con chip Apple W1 y cancelación adaptiva de ruido.', 199.00, 'https://images.unsplash.com/photo-1484704849700-f032a568e944?w=600&h=400&fit=crop&crop=center'),
  
  -- GAMING
  ('PlayStation 5', 'Sony', 'Consola de nueva generación con SSD ultrarrápido, ray tracing y audio 3D.', 499.00, 'https://images.unsplash.com/photo-1606813907291-d86efa9b94db?w=600&h=400&fit=crop&crop=center'),
  ('Xbox Series X', 'Microsoft', 'La Xbox más potente con 4K real, 120fps y carga ultrarrápida.', 499.00, 'https://images.unsplash.com/photo-1621259182978-fbf93132d53d?w=600&h=400&fit=crop&crop=center'),
  ('Nintendo Switch OLED', 'Nintendo', 'Consola híbrida con pantalla OLED vibrante de 7" y soporte ajustable.', 349.00, 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=600&h=400&fit=crop&crop=center'),
  ('Steam Deck', 'Valve', 'PC gaming portátil con acceso a toda la biblioteca de Steam.', 649.00, 'https://images.unsplash.com/photo-1640955014216-75201056c829?w=600&h=400&fit=crop&crop=center'),
  
  -- PERIFÉRICOS Y ACCESORIOS
  ('Magic Mouse', 'Apple', 'Mouse inalámbrico con superficie táctil Multi-Touch y batería recargable.', 99.00, 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=600&h=400&fit=crop&crop=center'),
  ('Magic Keyboard', 'Apple', 'Teclado inalámbrico con teclas de tijera y teclado numérico integrado.', 199.00, 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&h=400&fit=crop&crop=center'),
  ('Logitech MX Master 3S', 'Logitech', 'Mouse ergonómico de precisión con desplazamiento ultrarrápido y conectividad universal.', 99.00, 'https://images.unsplash.com/photo-1563297007-0686b7003af7?w=600&h=400&fit=crop&crop=center'),
  ('Corsair K95 RGB', 'Corsair', 'Teclado mecánico gaming con switches Cherry MX, iluminación RGB y teclas macro.', 199.00, 'https://images.unsplash.com/photo-1541140532154-b024d705b90a?w=600&h=400&fit=crop&crop=center'),
  ('Razer DeathAdder V3', 'Razer', 'Mouse gaming ergonómico con sensor de 30,000 DPI y switches ópticos.', 89.00, 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=600&h=400&fit=crop&crop=center'),
  
  -- MONITORES Y DISPLAYS
  ('Apple Studio Display', 'Apple', 'Monitor 5K de 27" con cámara Center Stage, audio espacial y conectividad Thunderbolt.', 1599.00, 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=600&h=400&fit=crop&crop=center'),
  ('Samsung Odyssey G9', 'Samsung', 'Monitor gaming curvo ultrawide de 49" con resolución 5120x1440 y 240Hz.', 1299.00, 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=600&h=400&fit=crop&crop=center'),
  ('LG UltraFine 4K', 'LG', 'Monitor 4K de 24" con Thunderbolt 3 y compatibilidad perfecta con Mac.', 699.00, 'https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=600&h=400&fit=crop&crop=center'),
  
  -- CÁMARAS Y STREAMING
  ('Logitech C920s HD', 'Logitech', 'Webcam HD con corrección automática de luz, micrófono dual y privacidad shutter.', 129.00, 'https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04?w=600&h=400&fit=crop&crop=center'),
  ('Blue Yeti USB', 'Blue', 'Micrófono profesional USB con múltiples patrones de captación y monitoreo en tiempo real.', 149.00, 'https://images.unsplash.com/photo-1590602847861-f357a9332bbc?w=600&h=400&fit=crop&crop=center'),
  ('Elgato Stream Deck', 'Elgato', 'Controlador de streaming con 15 teclas LCD personalizables para content creators.', 199.00, 'https://images.unsplash.com/photo-1589254065878-42c9da997008?w=600&h=400&fit=crop&crop=center'),
  
  -- SMARTWATCH Y WEARABLES
  ('Apple Watch Series 9', 'Apple', 'Smartwatch con chip S9, pantalla más brillante y nuevos gestos táctiles.', 399.00, 'https://images.unsplash.com/photo-1579586337278-3f436f25d4d0?w=600&h=400&fit=crop&crop=center'),
  ('Apple Watch Ultra 2', 'Apple', 'Smartwatch resistente para deportes extremos con batería de 36 horas.', 799.00, 'https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?w=600&h=400&fit=crop&crop=center'),
  
  -- SMART HOME
  ('HomePod mini', 'Apple', 'Altavoz inteligente compacto con Siri, audio 360° y integración HomeKit.', 99.00, 'https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=600&h=400&fit=crop&crop=center'),
  ('Amazon Echo Dot 5', 'Amazon', 'Altavoz inteligente compacto con Alexa, sonido mejorado y hub smart home.', 59.00, 'https://images.unsplash.com/photo-1543512214-318c7553f230?w=600&h=400&fit=crop&crop=center'),
  
  -- ACCESORIOS Y GADGETS
  ('MagSafe Battery Pack', 'Apple', 'Batería portátil inalámbrica magnética para iPhone con carga optimizada.', 99.00, 'https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=600&h=400&fit=crop&crop=center'),
  ('Anker PowerBank 20K', 'Anker', 'Batería portátil de 20,000mAh con carga rápida PD y múltiples puertos.', 59.00, 'https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=600&h=400&fit=crop&crop=center')
) AS producto_data(nombre, marca, descripcion, precio, imagen)
ON CONFLICT DO NOTHING;

-- Asignar productos a categorías
WITH categoria_mappings AS (
  SELECT 
    p.pro_id,
    CASE 
      WHEN p.pro_nombre LIKE '%iPhone%' OR p.pro_nombre LIKE '%Galaxy%' OR p.pro_nombre LIKE '%Pixel%' THEN 'Móviles'
      WHEN p.pro_nombre LIKE '%iPad%' OR p.pro_nombre LIKE '%Tab%' THEN 'Móviles'
      WHEN p.pro_nombre LIKE '%MacBook%' OR p.pro_nombre LIKE '%Dell%' OR p.pro_nombre LIKE '%HP%' OR p.pro_nombre LIKE '%Lenovo%' OR p.pro_nombre LIKE '%ASUS%' THEN 'Computación'
      WHEN p.pro_nombre LIKE '%AirPods%' OR p.pro_nombre LIKE '%Sony WH%' OR p.pro_nombre LIKE '%Bose%' OR p.pro_nombre LIKE '%Beats%' THEN 'Audio'
      WHEN p.pro_nombre LIKE '%PlayStation%' OR p.pro_nombre LIKE '%Xbox%' OR p.pro_nombre LIKE '%Nintendo%' OR p.pro_nombre LIKE '%Steam%' THEN 'Gaming'
      WHEN p.pro_nombre LIKE '%Watch%' THEN 'Accesorios'
      WHEN p.pro_nombre LIKE '%Monitor%' OR p.pro_nombre LIKE '%Display%' THEN 'Computación'
      WHEN p.pro_nombre LIKE '%Mouse%' OR p.pro_nombre LIKE '%Keyboard%' OR p.pro_nombre LIKE '%Webcam%' OR p.pro_nombre LIKE '%Stream%' THEN 'Accesorios'
      WHEN p.pro_nombre LIKE '%HomePod%' OR p.pro_nombre LIKE '%Echo%' THEN 'Hogar'
      ELSE 'Tecnología'
    END as categoria_nombre
  FROM producto p
)
INSERT INTO producto_categoria (cat_id, pro_id)
SELECT c.cat_id, cm.pro_id
FROM categoria_mappings cm
JOIN categoria_producto c ON c.cat_nombre = cm.categoria_nombre
ON CONFLICT DO NOTHING;

-- Métodos de pago
INSERT INTO metodos_pago (tipo_metodo, datos_encriptados) VALUES 
  ('tarjeta', '****-****-****-4242'),
  ('paypal', 'demo@buyflow.com'),
  ('transferencia', 'CUENTA-****-1234')
ON CONFLICT DO NOTHING;

-- Pedido de ejemplo con múltiples productos
WITH u AS (SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com'),
     m AS (SELECT met_id FROM metodos_pago LIMIT 1),
     p1 AS (SELECT pro_id, pro_precio FROM producto WHERE pro_nombre = 'AirPods Pro 2'),
     p2 AS (SELECT pro_id, pro_precio FROM producto WHERE pro_nombre = 'Magic Mouse'),
     p3 AS (SELECT pro_id, pro_precio FROM producto WHERE pro_nombre = 'Logitech MX Master 3S'),
     ins_pedido AS (
       INSERT INTO pedido (usu_id, met_id, estado_pedido, direccion_envio, fecha_pedido)
       SELECT u.usu_id, m.met_id, 'pending', 'Av. Reforma 123, Col. Centro, CDMX, CP 06000', NOW()
       FROM u, m
       RETURNING ped_id
     )
INSERT INTO detalles_pedido (ped_id, pro_id, cantidad, precio_unitario, comision_unitaria)
SELECT ip.ped_id, p1.pro_id, 1, p1.pro_precio, 0 FROM ins_pedido ip, p1
UNION ALL
SELECT ip.ped_id, p2.pro_id, 2, p2.pro_precio, 0 FROM ins_pedido ip, p2
UNION ALL  
SELECT ip.ped_id, p3.pro_id, 1, p3.pro_precio, 0 FROM ins_pedido ip, p3;

-- Items de ejemplo en el carrito
INSERT INTO carrito (usu_id, pro_id, cantidad)
SELECT u.usu_id, p.pro_id, 1
FROM (SELECT usu_id FROM usuario WHERE usu_email = 'demo@buyflow.com') u,
     (SELECT pro_id FROM producto WHERE pro_nombre IN ('iPhone 15 Pro', 'MacBook Air M2') LIMIT 2) p
ON CONFLICT DO NOTHING;

-- Estadísticas finales
SELECT 'RESUMEN DE DATOS INSERTADOS' as info;
SELECT COUNT(*) as total_productos FROM producto;
SELECT COUNT(*) as total_categorias FROM categoria_producto;
SELECT COUNT(*) as productos_por_categoria, c.cat_nombre
FROM producto_categoria pc
JOIN categoria_producto c ON pc.cat_id = c.cat_id
GROUP BY c.cat_nombre
ORDER BY COUNT(*) DESC;

SELECT 'DATOS COMPLETOS INSERTADOS EXITOSAMENTE - READY TO TEST!' as mensaje;