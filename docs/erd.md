\# Entity Relationship Diagram



```mermaid

erDiagram



USERS {

&#x20;   INT id

&#x20;   VARCHAR username

&#x20;   VARCHAR password

&#x20;   VARCHAR email

}



PASIEN {

&#x20;   INT id

&#x20;   VARCHAR nama

&#x20;   TEXT alamat

&#x20;   VARCHAR no\_hp

}



REKAM\_MEDIS {

&#x20;   INT id

&#x20;   INT pasien\_id

&#x20;   TEXT diagnosa

&#x20;   DATE tanggal

}



USERS ||--o{ REKAM\_MEDIS : mengelola

PASIEN ||--o{ REKAM\_MEDIS : memiliki

```

