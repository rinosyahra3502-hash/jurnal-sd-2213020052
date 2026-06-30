# API Contract

## 1. GET /api/v1/profile
Mengambil data profil pengguna.

### Response

```json
{
  "id": 1,
  "username": "rino",
  "email": "rino@gmail.com",
  "avatar_url": "https://image.com/avatar.png"
}
```

---

## 2. POST /api/v1/login

### Request

```json
{
  "username": "rino",
  "password": "123456"
}
```

### Response

```json
{
  "status": "success",
  "message": "Login berhasil",
  "token": "eyJhbGciOiJIUzI1NiJ9"
}
```

---

## 3. GET /api/v1/patients

Mengambil seluruh data pasien.

---

## 4. POST /api/v1/patients

Menambahkan data pasien baru.

---

## 5. GET /api/v1/medical-records

Mengambil data rekam medis.