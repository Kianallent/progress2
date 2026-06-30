# Simple LMS - Docker & Django Foundation

## Deskripsi

Simple LMS merupakan proyek dasar Learning Management System (LMS) yang dibangun menggunakan Django dan PostgreSQL dengan Docker Compose sebagai media containerization.

Project ini dibuat sebagai pemenuhan tugas **Progress 1 - Docker & Django Foundation** pada mata kuliah Sisi Server.

---

## Teknologi yang Digunakan

- Python 3.11
- Django 5.2
- PostgreSQL 15
- Docker
- Docker Compose

---

## Struktur Project

```
simple-lms/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── asgi.py
│   └── __init__.py
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env.example
├── manage.py
└── README.md
```

---

## Persyaratan

Pastikan telah menginstall:

- Docker
- Docker Compose

Cek instalasi:

```bash
docker --version
docker compose version
```

---

## Cara Menjalankan Project

### 1. Clone Repository

```bash
git clone https://github.com/Kianallent/Progres1_Sisi_server.git
cd simple-lms
```

---

### 2. Build Docker Image

```bash
docker compose up --build
```

atau

```bash
docker compose up -d --build
```

---

### 3. Melihat Status Container

```bash
docker compose ps
```

---

### 4. Menjalankan Migration

```bash
docker compose exec web python manage.py migrate
```

---

### 5. Membuat Superuser

```bash
docker compose exec web python manage.py createsuperuser
```

---

### 6. Menjalankan Aplikasi

Buka browser:

```
http://localhost:8000
```

---

### 7. Login Admin

```
http://localhost:8000/admin
```

---

## Docker Services

Project terdiri dari dua container:

| Service | Image | Port |
|----------|-------|------|
| Django Web | Python 3.11 | 8000 |
| PostgreSQL | postgres:15-alpine | 5432 |

---

## Environment Variables

File `.env.example`

```
DEBUG=True

DB_NAME=lms_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=database
DB_PORT=5432
```

---

## Docker Commands

Menjalankan project

```bash
docker compose up -d
```

Build ulang

```bash
docker compose up --build
```

Melihat log

```bash
docker compose logs
```

Menghentikan container

```bash
docker compose down
```

Menghapus container beserta volume

```bash
docker compose down -v
```

---

## Hasil Pengujian

Berikut hasil implementasi project:

✅ Docker Compose berhasil dijalankan

✅ Django berjalan pada:

```
http://localhost:8000
```

✅ PostgreSQL berhasil terkoneksi

✅ Migration berhasil dijalankan

✅ Django Admin dapat diakses

---

## Screenshot

### Halaman Welcome Django

![Simple LMS](screnshot/DjangoHome.png)

---

### Halaman Django Admin

![Simple LMS](screnshot/DjangoAdmin.png)

---

## Author

**Nama**

Kian Allentabhima Rizqiawan

**Nim**

A11.2023.15402

**Mata Kuliah**

Sisi Server

**Project**

Progress 1 — Simple LMS Docker & Django Foundation