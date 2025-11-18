-- =====================================================
-- Ejercicio 4.2: Consultas SQL para Tienda Online
-- Consultas específicas para extraer información relevante
-- =====================================================

USE tienda_electronica;

-- =====================================================
-- CONSULTA 1: Top 5 de productos más vendidos durante el último trimestre
-- Mostrar: nombre del producto, categoría, cantidad total vendida e importe total generado
-- =====================================================
SELECT 
    p.nombre AS nombre_producto,
    c.nombre AS categoria,
    SUM(dp.cantidad) AS cantidad_total_vendida,
    SUM(dp.subtotal) AS importe_total_generado
FROM 
    detalles_pedido dp
    INNER JOIN productos p ON dp.producto_id = p.producto_id
    INNER JOIN categorias c ON p.categoria_id = c.categoria_id
    INNER JOIN pedidos ped ON dp.pedido_id = ped.pedido_id
WHERE 
    ped.fecha_pedido >= DATE_SUB(CURDATE(), INTERVAL 3 MONTH)
    AND ped.estado != 'cancelado'
GROUP BY 
    p.producto_id, p.nombre, c.nombre
ORDER BY 
    cantidad_total_vendida DESC, importe_total_generado DESC
LIMIT 5;

-- =====================================================
-- CONSULTA 2: Valor promedio de los pedidos por cliente
-- Mostrar: nombre del cliente, número total de pedidos y valor promedio
-- Solo para clientes que hayan realizado al menos 3 pedidos
-- =====================================================
SELECT 
    CONCAT(cl.nombre, ' ', cl.apellido) AS nombre_cliente,
    COUNT(ped.pedido_id) AS numero_total_pedidos,
    AVG(ped.total) AS valor_promedio_pedidos,
    SUM(ped.total) AS total_gastado
FROM 
    clientes cl
    INNER JOIN pedidos ped ON cl.cliente_id = ped.cliente_id
WHERE 
    ped.estado != 'cancelado'
GROUP BY 
    cl.cliente_id, cl.nombre, cl.apellido
HAVING 
    COUNT(ped.pedido_id) >= 3
ORDER BY 
    valor_promedio_pedidos DESC, numero_total_pedidos DESC;

-- =====================================================
-- CONSULTA 3: Productos que nunca han sido vendidos
-- Mostrar: nombre, precio, categoría y tiempo en inventario (en días)
-- =====================================================
SELECT 
    p.nombre AS nombre_producto,
    p.precio,
    c.nombre AS categoria,
    DATEDIFF(CURDATE(), p.fecha_creacion) AS dias_en_inventario,
    p.stock AS stock_actual,
    p.sku
FROM 
    productos p
    INNER JOIN categorias c ON p.categoria_id = c.categoria_id
    LEFT JOIN detalles_pedido dp ON p.producto_id = dp.producto_id
WHERE 
    dp.detalle_id IS NULL
    AND p.activo = TRUE
ORDER BY 
    dias_en_inventario DESC, p.nombre;

-- =====================================================
-- CONSULTA 4: Clientes premium y sus categorías preferidas
-- Clientes premium: aquellos cuyas compras totales superan los $5,000
-- Mostrar: nombre del cliente, categoría preferida, monto total gastado por categoría
-- Ordenado por monto total gastado
-- =====================================================
SELECT 
    CONCAT(cl.nombre, ' ', cl.apellido) AS nombre_cliente,
    c.nombre AS categoria_preferida,
    SUM(dp.subtotal) AS monto_total_por_categoria,
    COUNT(DISTINCT ped.pedido_id) AS pedidos_en_categoria,
    (SELECT SUM(ped2.total) 
     FROM pedidos ped2 
     WHERE ped2.cliente_id = cl.cliente_id 
     AND ped2.estado != 'cancelado') AS total_gastado_cliente
FROM 
    clientes cl
    INNER JOIN pedidos ped ON cl.cliente_id = ped.cliente_id
    INNER JOIN detalles_pedido dp ON ped.pedido_id = dp.pedido_id
    INNER JOIN productos p ON dp.producto_id = p.producto_id
    INNER JOIN categorias c ON p.categoria_id = c.categoria_id
WHERE 
    ped.estado != 'cancelado'
    AND cl.cliente_id IN (
        -- Subconsulta: clientes premium (total gastado > $5,000)
        SELECT ped2.cliente_id
        FROM pedidos ped2
        WHERE ped2.estado != 'cancelado'
        GROUP BY ped2.cliente_id
        HAVING SUM(ped2.total) > 5000
    )
GROUP BY 
    cl.cliente_id, cl.nombre, cl.apellido, c.categoria_id, c.nombre
ORDER BY 
    total_gastado_cliente DESC, monto_total_por_categoria DESC;

-- =====================================================
-- CONSULTA ADICIONAL (BONUS): Resumen de ventas por mes del último año
-- Esta consulta adicional proporciona información útil sobre tendencias de ventas
-- =====================================================
SELECT 
    DATE_FORMAT(ped.fecha_pedido, '%Y-%m') AS mes,
    COUNT(DISTINCT ped.pedido_id) AS total_pedidos,
    COUNT(DISTINCT ped.cliente_id) AS clientes_unicos,
    SUM(dp.cantidad) AS productos_vendidos,
    SUM(ped.total) AS ingresos_totales,
    AVG(ped.total) AS ticket_promedio
FROM 
    pedidos ped
    INNER JOIN detalles_pedido dp ON ped.pedido_id = dp.pedido_id
WHERE 
    ped.fecha_pedido >= DATE_SUB(CURDATE(), INTERVAL 12 MONTH)
    AND ped.estado != 'cancelado'
GROUP BY 
    DATE_FORMAT(ped.fecha_pedido, '%Y-%m')
ORDER BY 
    mes DESC;

-- =====================================================
-- FIN DEL SCRIPT
-- =====================================================

