# Simple LMS - Django ORM Project

## 📌 Project Description
Simple Learning Management System (LMS) built using Django ORM focusing on:

- Database design with relational models
- Query optimization using select_related & prefetch_related
- Custom QuerySet implementation
- Django Admin customization
- N+1 query problem demonstration

---

## 🏗️ Tech Stack
- Django 6.x
- PostgreSQL
- Docker
- Python 3.11

---

## 📦 Features

### 1. User Management
- Custom User model with roles:
  - Admin
  - Instructor
  - Student

### 2. Course Structure
- Category (self-referencing hierarchy)
- Course (instructor, category)
- Lesson (ordered content)

### 3. Enrollment System
- Student course enrollment
- Unique constraint (no duplicate enrollment)

### 4. Progress Tracking
- Track completed lessons per student

---

## ⚙️ Query Optimization

### ❌ N+1 Problem Example
- Multiple queries executed per loop iteration
- Inefficient database access

### ✅ Optimized Query
- Using `select_related` for ForeignKey
- Using `prefetch_related` for reverse relations

---

## 📊 Query Comparison Result

| Method | Query Count | Performance |
|--------|------------|------------|
| N+1 Problem | High (10–20+) | Slow |
| Optimized Query | Low (3–6) | Fast |

---

## 🧪 How to Run

### 1. Setup Docker
```bash
docker compose up -d --build