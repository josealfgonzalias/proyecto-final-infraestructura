CREATE DATABASE IF NOT EXISTS academicaview;
USE academicaview;

CREATE TABLE IF NOT EXISTS usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  email VARCHAR(150) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  rol ENUM('estudiante', 'profesor', 'admin') DEFAULT 'estudiante',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS estudiantes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  usuario_id INT,
  codigo VARCHAR(20) UNIQUE NOT NULL,
  programa VARCHAR(100),
  semestre INT DEFAULT 1,
  FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

CREATE TABLE IF NOT EXISTS cursos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  descripcion TEXT,
  profesor_id INT,
  creditos INT DEFAULT 3
);

CREATE TABLE IF NOT EXISTS inscripciones (
  id INT AUTO_INCREMENT PRIMARY KEY,
  estudiante_id INT,
  curso_id INT,
  nota DECIMAL(3,1) DEFAULT NULL,
  fecha_inscripcion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
  FOREIGN KEY (curso_id) REFERENCES cursos(id)
);

-- Datos de prueba
INSERT INTO usuarios (nombre, apellido, email, password, rol) VALUES
  ('Admin', 'Sistema', 'admin@academia.com', 'admin123', 'admin'),
  ('Juan', 'Pérez', 'juan@academia.com', 'juan123', 'estudiante'),
  ('María', 'López', 'maria@academia.com', 'maria123', 'profesor');

INSERT INTO cursos (nombre, descripcion, profesor_id, creditos) VALUES
  ('Redes I', 'Fundamentos de redes de computadoras', 3, 3),
  ('Infraestructura', 'Administración de infraestructura TI', 3, 3),
  ('Base de Datos', 'Diseño y gestión de bases de datos', 3, 4);

INSERT INTO estudiantes (usuario_id, codigo, programa, semestre) VALUES
  (2, 'EST001', 'Ingeniería de Sistemas', 5);

INSERT INTO inscripciones (estudiante_id, curso_id, nota) VALUES
  (1, 1, 4.5),
  (1, 2, 3.8),
  (1, 3, 4.2);
