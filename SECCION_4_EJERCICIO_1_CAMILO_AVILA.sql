-- =====================================================
-- Ejercicio 4.1: Diseño de Base de Datos para Tienda Online
-- Base de datos para una tienda en línea de productos electrónicos
-- =====================================================

-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS tienda_electronica;
USE tienda_electronica;

-- =====================================================
-- Tabla: categorias
-- Almacena las categorías de productos (ej: Smartphones, Laptops, Tablets)
-- =====================================================
CREATE TABLE categorias (
    categoria_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion TEXT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activa BOOLEAN DEFAULT TRUE,
    CONSTRAINT chk_nombre_categoria CHECK (LENGTH(TRIM(nombre)) > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- Tabla: productos
-- Almacena información de los productos electrónicos
-- Relación: Muchos productos pertenecen a una categoría (N:1)
-- =====================================================
CREATE TABLE productos (
    producto_id INT AUTO_INCREMENT PRIMARY KEY,
    categoria_id INT NOT NULL,
    nombre VARCHAR(200) NOT NULL,
    descripcion TEXT,
    precio DECIMAL(10, 2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    sku VARCHAR(50) NOT NULL UNIQUE,
    marca VARCHAR(100),
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,
    CONSTRAINT chk_precio_positivo CHECK (precio >= 0),
    CONSTRAINT chk_stock_no_negativo CHECK (stock >= 0),
    CONSTRAINT chk_nombre_producto CHECK (LENGTH(TRIM(nombre)) > 0),
    CONSTRAINT chk_sku_valido CHECK (LENGTH(TRIM(sku)) > 0),
    FOREIGN KEY (categoria_id) REFERENCES categorias(categoria_id) 
        ON DELETE RESTRICT 
        ON UPDATE CASCADE,
    INDEX idx_categoria (categoria_id),
    INDEX idx_sku (sku),
    INDEX idx_activo (activo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- Tabla: clientes
-- Almacena información de los clientes
-- =====================================================
CREATE TABLE clientes (
    cliente_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    telefono VARCHAR(20),
    direccion TEXT,
    ciudad VARCHAR(100),
    codigo_postal VARCHAR(20),
    pais VARCHAR(100) DEFAULT 'México',
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,
    CONSTRAINT chk_email_valido CHECK (email LIKE '%@%.%'),
    CONSTRAINT chk_nombre_cliente CHECK (LENGTH(TRIM(nombre)) > 0),
    CONSTRAINT chk_apellido_cliente CHECK (LENGTH(TRIM(apellido)) > 0),
    INDEX idx_email (email),
    INDEX idx_activo (activo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- Tabla: pedidos
-- Almacena información de los pedidos realizados
-- Relación: Un cliente puede tener muchos pedidos (1:N)
-- =====================================================
CREATE TABLE pedidos (
    pedido_id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    numero_pedido VARCHAR(50) NOT NULL UNIQUE,
    fecha_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_entrega_estimada DATE,
    fecha_entrega_real DATE,
    estado ENUM('pendiente', 'procesando', 'enviado', 'entregado', 'cancelado') 
        DEFAULT 'pendiente',
    subtotal DECIMAL(10, 2) NOT NULL,
    impuesto DECIMAL(10, 2) DEFAULT 0.00,
    descuento DECIMAL(10, 2) DEFAULT 0.00,
    total DECIMAL(10, 2) NOT NULL,
    metodo_pago ENUM('tarjeta', 'paypal', 'transferencia', 'efectivo') NOT NULL,
    direccion_entrega TEXT NOT NULL,
    notas TEXT,
    CONSTRAINT chk_subtotal_positivo CHECK (subtotal >= 0),
    CONSTRAINT chk_impuesto_no_negativo CHECK (impuesto >= 0),
    CONSTRAINT chk_descuento_no_negativo CHECK (descuento >= 0),
    CONSTRAINT chk_total_positivo CHECK (total >= 0),
    CONSTRAINT chk_numero_pedido_valido CHECK (LENGTH(TRIM(numero_pedido)) > 0),
    FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id) 
        ON DELETE RESTRICT 
        ON UPDATE CASCADE,
    INDEX idx_cliente (cliente_id),
    INDEX idx_fecha_pedido (fecha_pedido),
    INDEX idx_estado (estado),
    INDEX idx_numero_pedido (numero_pedido)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- Tabla: detalles_pedido
-- Almacena los productos incluidos en cada pedido
-- Relación: Muchos a muchos entre pedidos y productos
-- Un pedido puede tener muchos productos (1:N)
-- Un producto puede estar en muchos pedidos (1:N)
-- =====================================================
CREATE TABLE detalles_pedido (
    detalle_id INT AUTO_INCREMENT PRIMARY KEY,
    pedido_id INT NOT NULL,
    producto_id INT NOT NULL,
    cantidad INT NOT NULL,
    precio_unitario DECIMAL(10, 2) NOT NULL,
    descuento DECIMAL(10, 2) DEFAULT 0.00,
    subtotal DECIMAL(10, 2) NOT NULL,
    CONSTRAINT chk_cantidad_positiva CHECK (cantidad > 0),
    CONSTRAINT chk_precio_unitario_positivo CHECK (precio_unitario >= 0),
    CONSTRAINT chk_descuento_detalle_no_negativo CHECK (descuento >= 0),
    CONSTRAINT chk_subtotal_detalle_positivo CHECK (subtotal >= 0),
    FOREIGN KEY (pedido_id) REFERENCES pedidos(pedido_id) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(producto_id) 
        ON DELETE RESTRICT 
        ON UPDATE CASCADE,
    INDEX idx_pedido (pedido_id),
    INDEX idx_producto (producto_id),
    UNIQUE KEY uk_pedido_producto (pedido_id, producto_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- INSERCIÓN DE DATOS DE MUESTRA
-- =====================================================

-- Insertar categorías
INSERT INTO categorias (nombre, descripcion) VALUES
('Smartphones', 'Teléfonos inteligentes de última generación'),
('Laptops', 'Computadoras portátiles para trabajo y entretenimiento'),
('Tablets', 'Dispositivos tablet para productividad y entretenimiento'),
('Auriculares', 'Auriculares inalámbricos y con cable'),
('Accesorios', 'Cargadores, fundas, protectores y más');

-- Insertar productos
INSERT INTO productos (categoria_id, nombre, descripcion, precio, stock, sku, marca) VALUES
(1, 'Smartphone Pro Max 256GB', 'Teléfono inteligente con pantalla OLED de 6.7 pulgadas, cámara triple de 48MP', 899.99, 25, 'SPH-001', 'TechBrand'),
(1, 'Smartphone Lite 128GB', 'Versión económica con excelente rendimiento y batería de larga duración', 399.99, 50, 'SPH-002', 'TechBrand'),
(2, 'Laptop UltraBook 15"', 'Laptop ultradelgada con procesador Intel i7, 16GB RAM, SSD 512GB', 1299.99, 15, 'LAP-001', 'CompuTech'),
(2, 'Laptop Gaming 17"', 'Laptop para gaming con GPU dedicada, 32GB RAM, SSD 1TB', 1999.99, 10, 'LAP-002', 'GameTech'),
(3, 'Tablet Pro 12.9"', 'Tablet profesional con pantalla Retina, lápiz óptico incluido', 799.99, 20, 'TAB-001', 'TabTech'),
(3, 'Tablet Mini 8"', 'Tablet compacta ideal para lectura y entretenimiento', 249.99, 30, 'TAB-002', 'TabTech'),
(4, 'Auriculares Inalámbricos Pro', 'Auriculares con cancelación de ruido activa y batería de 30 horas', 199.99, 40, 'AUD-001', 'SoundMax'),
(4, 'Auriculares Gaming RGB', 'Auriculares para gaming con iluminación RGB y micrófono retráctil', 149.99, 35, 'AUD-002', 'GameSound'),
(5, 'Cargador Rápido 65W', 'Cargador USB-C de carga rápida compatible con múltiples dispositivos', 29.99, 100, 'ACC-001', 'PowerTech'),
(5, 'Funda Protectora Premium', 'Funda de silicona con protección contra caídas', 19.99, 150, 'ACC-002', 'ProtectMax');

-- Insertar clientes
INSERT INTO clientes (nombre, apellido, email, telefono, direccion, ciudad, codigo_postal, pais) VALUES
('Juan', 'Pérez', 'juan.perez@email.com', '+52 55 1234 5678', 'Av. Reforma 123, Col. Centro', 'Ciudad de México', '06000', 'México'),
('María', 'García', 'maria.garcia@email.com', '+52 55 2345 6789', 'Calle Insurgentes 456', 'Guadalajara', '44100', 'México'),
('Carlos', 'Rodríguez', 'carlos.rodriguez@email.com', '+52 55 3456 7890', 'Av. Constitución 789', 'Monterrey', '64000', 'México'),
('Ana', 'Martínez', 'ana.martinez@email.com', '+52 55 4567 8901', 'Blvd. Revolución 321', 'Puebla', '72000', 'México'),
('Luis', 'Fernández', 'luis.fernandez@email.com', '+52 55 5678 9012', 'Calle Principal 654', 'Tijuana', '22000', 'México'),
('Laura', 'López', 'laura.lopez@email.com', '+52 55 6789 0123', 'Av. Juárez 987', 'León', '37000', 'México');

-- Insertar pedidos
INSERT INTO pedidos (cliente_id, numero_pedido, fecha_pedido, fecha_entrega_estimada, estado, subtotal, impuesto, descuento, total, metodo_pago, direccion_entrega) VALUES
(1, 'PED-2024-001', '2024-08-15 10:30:00', '2024-08-20', 'entregado', 899.99, 144.00, 0.00, 1043.99, 'tarjeta', 'Av. Reforma 123, Col. Centro, Ciudad de México, 06000'),
(2, 'PED-2024-002', '2024-08-18 14:20:00', '2024-08-23', 'entregado', 1299.99, 208.00, 50.00, 1457.99, 'paypal', 'Calle Insurgentes 456, Guadalajara, 44100'),
(3, 'PED-2024-003', '2024-09-01 09:15:00', '2024-09-06', 'entregado', 1999.99, 320.00, 100.00, 2219.99, 'tarjeta', 'Av. Constitución 789, Monterrey, 64000'),
(1, 'PED-2024-004', '2024-09-10 16:45:00', '2024-09-15', 'enviado', 399.99, 64.00, 0.00, 463.99, 'transferencia', 'Av. Reforma 123, Col. Centro, Ciudad de México, 06000'),
(4, 'PED-2024-005', '2024-09-12 11:30:00', '2024-09-17', 'procesando', 799.99, 128.00, 0.00, 927.99, 'tarjeta', 'Blvd. Revolución 321, Puebla, 72000'),
(2, 'PED-2024-006', '2024-09-15 13:20:00', '2024-09-20', 'pendiente', 199.99, 32.00, 0.00, 231.99, 'paypal', 'Calle Insurgentes 456, Guadalajara, 44100'),
(5, 'PED-2024-007', '2024-09-20 10:00:00', '2024-09-25', 'entregado', 149.99, 24.00, 0.00, 173.99, 'tarjeta', 'Calle Principal 654, Tijuana, 22000'),
(3, 'PED-2024-008', '2024-10-01 15:30:00', '2024-10-06', 'entregado', 249.99, 40.00, 10.00, 279.99, 'efectivo', 'Av. Constitución 789, Monterrey, 64000'),
(6, 'PED-2024-009', '2024-10-05 09:45:00', '2024-10-10', 'entregado', 29.99, 4.80, 0.00, 34.79, 'tarjeta', 'Av. Juárez 987, León, 37000'),
(4, 'PED-2024-010', '2024-10-10 12:15:00', '2024-10-15', 'enviado', 19.99, 3.20, 0.00, 23.19, 'paypal', 'Blvd. Revolución 321, Puebla, 72000'),
(1, 'PED-2024-011', '2024-10-15 14:00:00', '2024-10-20', 'entregado', 1299.99, 208.00, 0.00, 1507.99, 'tarjeta', 'Av. Reforma 123, Col. Centro, Ciudad de México, 06000'),
(2, 'PED-2024-012', '2024-10-18 16:30:00', '2024-10-23', 'entregado', 1999.99, 320.00, 150.00, 2169.99, 'tarjeta', 'Calle Insurgentes 456, Guadalajara, 44100');

-- Insertar detalles de pedidos
INSERT INTO detalles_pedido (pedido_id, producto_id, cantidad, precio_unitario, descuento, subtotal) VALUES
(1, 1, 1, 899.99, 0.00, 899.99),
(2, 3, 1, 1299.99, 50.00, 1249.99),
(3, 4, 1, 1999.99, 100.00, 1899.99),
(4, 2, 1, 399.99, 0.00, 399.99),
(5, 5, 1, 799.99, 0.00, 799.99),
(6, 7, 1, 199.99, 0.00, 199.99),
(7, 8, 1, 149.99, 0.00, 149.99),
(8, 6, 1, 249.99, 10.00, 239.99),
(9, 9, 1, 29.99, 0.00, 29.99),
(10, 10, 1, 19.99, 0.00, 19.99),
(11, 3, 1, 1299.99, 0.00, 1299.99),
(12, 4, 1, 1999.99, 150.00, 1849.99);

-- =====================================================
-- FIN DEL SCRIPT
-- =====================================================

