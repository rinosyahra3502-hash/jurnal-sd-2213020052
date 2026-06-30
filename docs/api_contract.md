\# API Contract



\## 1. User Profile



\*\*Endpoint\*\*



GET /api/v1/profile



\*\*Response Body\*\*



```json

{

&#x20;   "id": 1,

&#x20;   "username": "rino",

&#x20;   "email": "rino@gmail.com",

&#x20;   "avatar\_url": "https://image.com/avatar.png"

}

```



\---



\## 2. Login



\*\*Endpoint\*\*



POST /api/v1/login



\*\*Request Body\*\*



```json

{

&#x20;   "username": "rino",

&#x20;   "password": "123456"

}

```



\*\*Response Body\*\*



```json

{

&#x20;   "status": "success",

&#x20;   "message": "Login berhasil",

&#x20;   "token": "eyJhbGciOiJIUzI1NiJ9"

}

```

