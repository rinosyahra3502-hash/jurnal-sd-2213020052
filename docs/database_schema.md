\# Database Schema



Dokumen ini menjelaskan struktur tabel utama yang digunakan pada aplikasi Sistem Klinik.



\---



\## Tabel Users



Digunakan untuk menyimpan data akun pengguna sistem.



| Field | Tipe Data | Keterangan |

|--------|-----------|------------|

| id | INT | Primary Key |

| username | VARCHAR(100) | Username pengguna |

| password | VARCHAR(255) | Password terenkripsi |

| email | VARCHAR(100) | Email pengguna |



\---



\## Tabel Pasien



Digunakan untuk menyimpan data pasien.



| Field | Tipe Data | Keterangan |

|--------|-----------|------------|

| id | INT | Primary Key |

| nama | VARCHAR(100) | Nama pasien |

| alamat | TEXT | Alamat pasien |

| no\_hp | VARCHAR(20) | Nomor telepon pasien |



\---



\## Tabel Rekam Medis



Digunakan untuk menyimpan hasil pemeriksaan pasien.



| Field | Tipe Data | Keterangan |

|--------|-----------|------------|

| id | INT | Primary Key |

| pasien\_id | INT | Foreign Key ke tabel pasien |

| diagnosa | TEXT | Hasil diagnosa |

| tanggal | DATE | Tanggal pemeriksaan |



\---



\## Relasi Antar Tabel



\- Satu pasien dapat memiliki banyak rekam medis.

\- Rekam medis berhubungan dengan data pasien melalui field \*\*pasien\_id\*\*.

\- Data pengguna digunakan sebagai akun administrator yang mengelola sistem.

