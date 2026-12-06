-- Ingresamos una nueva localidad en Ubicaciones
INSERT INTO Ubicaciones (nombre, latitud, longitud, timezone)
VALUES ('Valdivia', -39.8142, -73.2459, 'America/Santiago');

-- Ingresamos un nuevo pronóstico basado en la nueva localidad
INSERT INTO pronosticos (id_ubicacion, fecha_hora, tipo_arrebol, prob)
VALUES (14,'2026-11-12 06:00:00-03:00', 0, 0.81);

-- Seleccionamos este registro desde pronosticos
SELECT * FROM pronosticos WHERE id_ubicacion=14;

-- Eliminamos la localidad
DELETE FROM Ubicaciones WHERE nombre = 'Valdivia';

-- Seleccionamos todas las ubicaciones
SELECT * FROM Ubicaciones;

-- Reconfiguramos los id de ubicaciones
SELECT setval(
    pg_get_serial_sequence('Ubicaciones', 'id_ubicacion'),
    COALESCE((SELECT MAX(id_ubicacion) FROM Ubicaciones), 1),
    true
);
