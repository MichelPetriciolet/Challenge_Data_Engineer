Data Challenge: ETL & API con Docker 🚀
Este proyecto implementa un pipeline de datos completo (ETL) y una API REST para consultar métricas de eventos de una plataforma. La solución está diseñada bajo el principio de Single Source of Truth (SSOT) y utiliza contenedores para facilitar su despliegue.

📋 Características Técnicas
Pipeline ETL: Procesa archivos JSON de eventos, realiza limpieza de datos y genera métricas diarias de negocio (usuarios únicos, búsquedas exitosas, compras, etc.).

API REST: Construida con FastAPI, permite consultar las métricas procesadas de forma interactiva.

Contenerización: Implementación completa con Docker para asegurar la portabilidad entre diferentes sistemas operativos (macOS, Windows, Linux).

Arquitectura: Diseño modular que separa la lógica de transformación de la lógica de entrega de datos.

🛠️ Requisitos previos
Para ejecutar este proyecto, solo necesitas tener instalado:

Docker Desktop (Recomendado) o Docker Engine.

🚀 Instrucciones de Ejecución (Docker)
Esta es la forma recomendada para probar el proyecto, ya que incluye todas las dependencias necesarias.

Construir la imagen:
Abre una terminal en la raíz del proyecto y ejecuta:

Bash
docker build -t challenge-de .
(Nota: Si usas Mac con chip M1/M2/M3, la imagen se construye automáticamente con soporte para Apple Silicon).

Correr el contenedor:

Bash
docker run -p 8000:8000 challenge-de
Acceder a la API:
Una vez que veas el mensaje "Uvicorn running", abre tu navegador en:
👉 http://localhost:8000/docs

🔍 Uso de la API
Endpoint: GET /daily_stats

Parámetro: date (Formato: YYYY-MM-DD).

Ejemplo de consulta: http://localhost:8000/daily_stats?date=2025-12-02

📁 Estructura del Proyecto
transform.py: Script de procesamiento y limpieza de datos (ETL).

main.py: Servidor de la API con FastAPI.

Dockerfile: Configuración para la creación de la imagen del contenedor.

requirements.txt: Dependencias del proyecto (Pandas, FastAPI, Uvicorn).

events_december_2025.json: Dataset original de eventos.

prompts.txt: Registro de la interacción con la IA para el desarrollo del reto.

⚙️ Notas de Desarrollo
Portabilidad: Se eliminaron todas las rutas absolutas (C:/...) y se reemplazaron por rutas relativas para asegurar que el código funcione en cualquier entorno.

Eficiencia: El ETL utiliza estructuras de datos óptimas para procesar grandes volúmenes de eventos en un solo paso.

Virtualización: Durante el desarrollo en macOS, se configuró la compatibilidad con Rosetta 2 para garantizar que el contenedor sea estable.