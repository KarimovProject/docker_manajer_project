# Pythonning engil va barqaror versiyasi
FROM python:3.11-slim

# Tizim paketlarini yangilash (Docker SDK uchun kerak bo'lishi mumkin)
RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Ishchi papka
WORKDIR /app

# Kutubxonalarni o'rnatish
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Loyihani nusxalash
COPY . .

# Django'ni ishga tushirish
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]