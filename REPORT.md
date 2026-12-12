# REPORT — Həftə 1: Mühit, formatlar və böyük fayllar

**Tələbə ID:** 2026201119  
**Qrup:** M656a  
**Fənn:** Python ilə Data Mühəndisliyi

## 1. Dataset haqqında

Dataset `gen_w1.py` generatoru vasitəsilə şəxsi tələbə ID-si ilə yaradılmışdır.

- Fayl: `sales_2026201119.csv`
- Sətir sayı: 1,061,361
- Fayl ölçüsü: 44.12 MB

## 2. Python Generator ilə emal

CSV faylı pandas istifadə edilmədən generator funksiyası ilə sətir-sətir oxunmuşdur.

- Emal edilən sətirlər: 1,061,361
- Kateqoriya × mağaza qruplarının sayı: 24
- Vergüllü amount dəyərlərinin sayı: 3,174
- Çevrilməyən sətirlərin sayı: 0
- Maksimum Python yaddaş istifadəsi: 0.08 MB

Vergüllə yazılmış onluq ədədlər nöqtə ilə əvəz edilərək düzgün rəqəmsal formata çevrilmişdir.

## 3. Formatların müqayisəsi

Bütün ölçmələr 3 dəfə aparılmış və orta nəticələr hesablanmışdır.

| Format | Ölçü (MB) | Yazma (san.) | Tam oxuma (san.) | Amount oxuma (san.) |
|---|---:|---:|---:|---:|
| JSONL | 101.31 | 3.9501 | 5.5032 | 4.5123 |
| Parquet Snappy | 8.16 | 0.8394 | 0.1494 | 0.0208 |
| Parquet Zstd | 5.03 | 0.8520 | 0.0716 | 0.0195 |

Nəticə: Parquet Zstd mənim dataset-im üçün ümumi olaraq ən səmərəli format olmuşdur. Ən kiçik fayl ölçüsünə və ən sürətli oxuma göstəricilərinə sahibdir. Snappy isə yazma sürətində cüzi üstünlük göstərmişdir.

## 4. Üç emal üsulunun müqayisəsi

| Üsul | Müddət (san.) | Yaddaş (MB) |
|---|---:|---:|
| Python Generator | 13.5487 | 0.07 |
| Pandas chunksize | 9.1411 | 4.26 |
| DuckDB | 0.3928 | 0.01 |

Bütün üsullarda 24 qrup əldə edilmişdir.

Generator və Pandas nəticələri eyni olmuşdur: True.

Generator və DuckDB nəticələri eyni olmuşdur: True.

Hər üç üsulda çevrilməyən sətirlərin sayı 0 olmuşdur.

Nəticə: DuckDB mənim ölçmələrimdə ən sürətli üsul olmuşdur.

Qeyd: Yaddaş göstəriciləri tracemalloc vasitəsilə ölçülmüş Python yaddaşını göstərir.

## 5. CSV-də vergül məsələsi

Store sütununda vergül olan mağaza adları CSV formatında dırnaq işarələri içərisində saxlanılır. Məsələn, `"Bakı, Nərimanov"`. CSV oxuyucusu dırnaq işarələrini nəzərə aldığı üçün bu vergül sütun ayırıcısı kimi qəbul edilmir və sütunlar sürüşmür.

## 6. Amount məlumatlarının emalı

Amount sütununda vergüllə yazılmış 3,174 dəyər aşkar edilmişdir. Bu dəyərlər vergülün nöqtə ilə əvəz edilməsi vasitəsilə düzgün ədədi formata çevrilmişdir. Nəticədə heç bir sətir itirilməmiş, çevrilməyən dəyərlərin sayı 0 olmuşdur.

## 7. Ümumi nəticə

Ölçmələrim göstərdi ki, Parquet Zstd yaddaş sahəsinə qənaət və oxuma sürəti baxımından ən yaxşı formatdır. DuckDB isə məlumatların qruplaşdırılması və emalı zamanı ən sürətli nəticəni göstərmişdir.

## 8. Əlavə alətlər

- cProfile: proqramın işləmə müddətini analiz etmək üçün istifadə edilmişdir.
- Parquet metadata: Parquet fayllarının strukturunu və sıxışdırma məlumatlarını araşdırmaq üçün istifadə edilmişdir.