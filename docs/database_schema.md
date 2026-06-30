\# Database Schema



\## Tabel Users



| Field | Tipe Data | Keterangan |

|--------|-----------|------------|

| id | INT | Primary Key |

| username | VARCHAR(100) | Username pengguna |

| password | VARCHAR(255) | Password |

| email | VARCHAR(100) | Email pengguna |



\---



\## Tabel Pasien



| Field | Tipe Data | Keterangan |

|--------|-----------|------------|

| id | INT | Primary Key |

| nama | VARCHAR(100) | Nama pasien |

| alamat | TEXT | Alamat |

| no\_hp | VARCHAR(20) | Nomor HP |



\---



\## Tabel Rekam Medis



| Field | Tipe Data | Keterangan |

|--------|-----------|------------|

| id | INT | Primary Key |

| pasien\_id | INT | Foreign Key |

| diagnosa | TEXT | Hasil diagnosa |

| tanggal | DATE | Tanggal pemeriksaan |

