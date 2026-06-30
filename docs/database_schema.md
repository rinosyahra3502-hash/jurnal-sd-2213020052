\# Database Schema



\## Tabel Users



| Field | Tipe Data |

|--------|-----------|

| id | INT |

| username | VARCHAR(100) |

| password | VARCHAR(255) |

| email | VARCHAR(100) |



\---



\## Tabel Pasien



| Field | Tipe Data |

|--------|-----------|

| id | INT |

| nama | VARCHAR(100) |

| alamat | TEXT |

| no\_hp | VARCHAR(20) |



\---



\## Tabel Rekam Medis



| Field | Tipe Data |

|--------|-----------|

| id | INT |

| pasien\_id | INT |

| diagnosa | TEXT |

| tanggal | DATE |

