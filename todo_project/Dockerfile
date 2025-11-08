# Python 3.12 slim image
FROM python:3.12-slim

# İş qovluğunu təyin et
WORKDIR /app

# Sistem paketləri və sertifikatları yüklə
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    curl \
    ca-certificates \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Python paketlərini yenilə və setuptools + wheel quraşdır
RUN pip install --upgrade pip setuptools wheel

# Python paketlərini yüklə
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Layihə fayllarını kopyala
COPY . .

# Django static faylları topla
RUN python manage.py collectstatic --noinput

# Portu aç
EXPOSE 8000

# Default əmr (Gunicorn)
CMD ["gunicorn", "todo_project.wsgi:application", "--bind", "0.0.0.0:8000"]
