# API Contract

Dokumen ini berisi daftar endpoint utama yang digunakan pada aplikasi Sistem Klinik.

---

# 1. User Profile

## Endpoint

GET /api/v1/profile

### Response Body

```json
{
    "id": 1,
    "username": "rino",
    "email": "rino@gmail.com",
    "avatar_url": "https://image.com/avatar.png"
}
```

---

# 2. Login

## Endpoint

POST /api/v1/login

### Request Body

```json
{
    "username": "rino",
    "password": "123456"
}
```

### Response Body

```json
{
    "status": "success",
    "message": "Login berhasil",
    "token": "eyJhbGciOiJIUzI1NiJ9"
}
```

---

# 3. Data Pasien

## Endpoint

GET /api/v1/patients

### Response Body

```json
[
    {
        "id":1,
        "nama":"Budi",
        "alamat":"Jakarta"
    }
]
```

---

# 4. Tambah Pasien

## Endpoint

POST /api/v1/patients

### Request Body

```json
{
    "nama":"Andi",
    "alamat":"Bandung",
    "no_hp":"08123456789"
}
```

### Response Body

```json
{
    "status":"success",
    "message":"Data pasien berhasil ditambahkan"
}
```

---

# 5. Rekam Medis

## Endpoint

GET /api/v1/medical-records

### Response Body

```json
[
    {
        "id":1,
        "pasien_id":1,
        "diagnosa":"Demam",
        "tanggal":"2026-07-01"
    }
]
```