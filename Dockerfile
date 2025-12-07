# Dockerfile
# Usa una imagen base oficial de Python
FROM python:3.10-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /usr/src/app

# Copia los archivos de dependencia e instálalos
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código de la aplicación
COPY app/ app/
# Copia la base de datos (si existe) y otros archivos de la raíz
COPY inventory.db .

# Expone el puerto que usará el servidor Flask (Gunicorn)
EXPOSE 5000

# Comando para correr la aplicación usando Gunicorn (servidor de producción)
# El microservicio se ejecuta al iniciar el contenedor
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:create_app()"]