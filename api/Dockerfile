FROM python:3.12-slim

WORKDIR /app

# 1. Copiar solo el archivo de dependencias primero
COPY requirements.txt .

# 2. Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# 3. Ahora copiar el codigo
COPY . .

# 4. Arrancar la app con uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]