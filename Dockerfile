# -----------------------------------------------
# Archivo: Dockerfile (Actualizado)
# -----------------------------------------------

# 1. Empezamos desde una imagen base oficial de Python
FROM python:3.12-slim

# 2. Creamos un directorio de trabajo
WORKDIR /app

# 3. (CAMBIO) Copia PRIMERO el archivo de requisitos
COPY requirements.txt .

# 4. (CAMBIO) Instala las dependencias (pytest)
RUN pip install -r requirements.txt

# 5. Copia el resto de tus archivos de código
COPY . .

# 6. Establece el comando por defecto (para jugar)
CMD ["python", "main_terminal.py"]