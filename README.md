# Sistema de Registro de Puntos de Interés Geoespacial

Este proyecto es una aplicación web contenerizada para registrar y consultar puntos de interés geográfico. Utiliza una arquitectura de microservicios orquestada con Docker Compose.

## 🏗️ Arquitectura y Tecnologías
* **Base de Datos:** PostgreSQL con extensión PostGIS (almacenamiento y cálculo espacial).
* **Backend (API REST):** Python con Flask y psycopg2.
* **Proxy Reverso:** Nginx (Enruta tráfico al backend).

## 🚀 Requisitos Previos
* Docker engine instalado.
* Docker Compose instalado.

## ⚙️ Instrucciones de Despliegue
1. Clonar este repositorio:
   `git clone <tu-url-del-repositorio>`
2. Ingresar al directorio del proyecto:
   `cd proyecto-geo`
3. Crear el archivo de variables de entorno a partir del ejemplo:
   `cp .env.example .env` (y configurar contraseñas si se desea).
4. Levantar los contenedores en segundo plano:
   `sudo docker compose up --build -d`

## 📡 Uso de la API (Endpoints)
El sistema incluye una carga inicial (seeding) de 5 puntos en Guatemala. El sistema responde en el puerto 8080.

* **Obtener todos los puntos:**
  `GET http://localhost:8080/puntos`
* **Filtrar por categoría (ej. natural):**
  `GET http://localhost:8080/puntos?categoria=natural`
* **Filtrar por proximidad (ej. puntos cerca del centro a 10km):**
  `GET http://localhost:8080/puntos?lat=14.6349&lon=-90.5132&radio=10000`

## 🛑 Detener el sistema
Para apagar los contenedores y red, sin perder los datos:
`sudo docker compose down`
