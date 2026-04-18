CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE IF NOT EXISTS puntos_interes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    categoria VARCHAR(50),
    ubicacion GEOMETRY(Point, 4326)
);

-- Carga inicial de datos (Seeding)
INSERT INTO puntos_interes (nombre, descripcion, categoria, ubicacion) VALUES
('Parque Central', 'Plaza principal y centro histórico', 'cultural', ST_SetSRID(ST_MakePoint(-90.5132, 14.6349), 4326)),
('Kaminaljuyu', 'Sitio arqueológico precolombino', 'cultural', ST_SetSRID(ST_MakePoint(-90.5529, 14.6322), 4326)),
('Volcán de Pacaya', 'Volcán activo con senderos', 'natural', ST_SetSRID(ST_MakePoint(-90.6015, 14.3808), 4326)),
('Mercado Central', 'Mercado de artesanías y gastronomía local', 'comercial', ST_SetSRID(ST_MakePoint(-90.5120, 14.6330), 4326)),
('Lago de Amatitlán', 'Cuerpo de agua cercano a la ciudad', 'natural', ST_SetSRID(ST_MakePoint(-90.5833, 14.4500), 4326));
