# 1. Imagen base de Python ligera
FROM python:3.11-slim

# 2. Directorio de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar requirements para instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiar el resto de  archivos (.py, .json, etc.)
COPY . .

# 5. Exponer el puerto de FastAPI
EXPOSE 8000

# 6. Ejecutar el ETL y luego iniciar la API
# Usamos 0.0.0.0 para que el puerto sea accesible desde fuera del contenedor
CMD python transform.py && uvicorn main:app --host 0.0.0.0 --port 8000