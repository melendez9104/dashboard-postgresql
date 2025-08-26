# Usa una imagen base de Python
FROM python:3.11-slim-buster

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia los archivos de requisitos e instala las dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del código de la aplicación
COPY . .

# Expone el puerto que usa tu aplicación Flask (por defecto 5000 )
EXPOSE 5000

# Comando para iniciar la aplicación Gunicorn (recomendado para producción)
# Gunicorn es un servidor WSGI que es más robusto que el servidor de desarrollo de Flask
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "src.main:app"]
