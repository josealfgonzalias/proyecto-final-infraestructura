# AcademicaView — Proyecto Final

Sistema académico con arquitectura de microservicios usando Docker, Docker Swarm y PySpark.

## Arquitectura

```
┌─────────────┐     ┌──────────────┐     ┌───────────────┐
│  Frontend   │────▶│ ms-usuarios  │────▶│               │
│  (Nginx:80) │     │  (Node:3001) │     │  MySQL :3306  │
│             │────▶│ ms-estudiantes│────▶│               │
│             │     │  (Node:3002) │     │               │
│             │────▶│ ms-analitica │────▶│               │
│             │     │  (Node:3003) │     └───────────────┘
└─────────────┘     └──────────────┘
                          
         ┌──────────────────┐
         │  PySpark         │ ←── análisis de datos
         │  (bajo demanda)  │
         └──────────────────┘
```

## Servicios

| Servicio         | Puerto | Descripción                        |
|-----------------|--------|------------------------------------|
| Frontend (Nginx) | 8080   | Interfaz web                       |
| ms-usuarios      | 3001   | Login, autenticación               |
| ms-estudiantes   | 3002   | Gestión de estudiantes y cursos    |
| ms-analitica     | 3003   | Estadísticas y reportes            |
| MySQL            | 3306   | Base de datos principal            |
| PySpark          | —      | Análisis de datos (bajo demanda)   |

## Requisitos

- Docker Desktop instalado
- Git instalado

## Cómo correr el proyecto

### 1. Levantar todos los servicios

```bash
docker compose up --build
```

### 2. Acceder a la aplicación

Abrir en el navegador: http://localhost:8080

Credenciales de prueba:
- Email: `admin@academia.com` / Password: `admin123`
- Email: `juan@academia.com` / Password: `juan123`

### 3. Correr el análisis PySpark

```bash
docker compose --profile analytics up pyspark
```

### 4. Bajar los servicios

```bash
docker compose down
```

## Docker Swarm

### Inicializar Swarm

```bash
docker swarm init
```

### Construir y publicar imágenes

```bash
docker build -t academica/ms-usuarios:latest ./backend/ms-usuarios
docker build -t academica/ms-estudiantes:latest ./backend/ms-estudiantes
docker build -t academica/ms-analitica:latest ./backend/ms-analitica
docker build -t academica/frontend:latest ./frontend
```

### Desplegar el stack

```bash
docker stack deploy -c docker-stack.yml academica
```

### Ver servicios del stack

```bash
docker service ls
```

### Eliminar el stack

```bash
docker stack rm academica
```

## Estructura del proyecto

```
proyecto-docker/
├── backend/
│   ├── ms-usuarios/         # Microservicio usuarios (Node.js)
│   │   ├── Dockerfile
│   │   ├── index.js
│   │   └── src/
│   ├── ms-estudiantes/      # Microservicio estudiantes (Node.js)
│   │   ├── Dockerfile
│   │   ├── index.js
│   │   └── src/
│   └── ms-analitica/        # Microservicio analítica (Node.js)
│       ├── Dockerfile
│       ├── index.js
│       └── src/
├── frontend/                # Interfaz web (HTML/CSS/JS + Nginx)
│   ├── Dockerfile
│   └── ...
├── pyspark/                 # Análisis de datos con PySpark
│   ├── Dockerfile
│   └── analisis.py
├── db/
│   └── init.sql             # Script de inicialización de BD
├── docker-compose.yml       # Desarrollo local
├── docker-stack.yml         # Docker Swarm
└── README.md
```

## PySpark — Qué hace

El script `pyspark/analisis.py` se conecta a MySQL y ejecuta 3 análisis:

1. **Notas por curso**: promedio, nota máxima/mínima y total de estudiantes por materia.
2. **Rendimiento por estudiante**: promedio general y número de cursos inscritos.
3. **Distribución de notas**: clasifica en Excelente / Bueno / Aprobado / Reprobado.

Los resultados se guardan como CSV en `/tmp/resultados/` dentro del contenedor.
