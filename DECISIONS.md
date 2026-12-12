# DECISIONS — Engineering Decisions

## Qərar 1: CSV-nin sətir-sətir oxunması

- Seçim: Python Generator.
- Rədd edilən alternativ: CSV faylının hamısını yaddaşa yükləmək.
- Səbəb: 1,061,361 sətirlik dataset-i az Python yaddaşı ilə emal etmək.

## Qərar 2: Amount məlumatlarının normallaşdırılması

- Seçim: Vergülün nöqtə ilə əvəz edilməsi.
- Rədd edilən alternativ: Vergüllü dəyərlərin silinməsi.
- Səbəb: 3,174 vergüllü dəyərin hamısını qoruyub düzgün ədədə çevirmək.

## Qərar 3: Parquet formatının seçilməsi

- Seçim: Parquet Zstd.
- Rədd edilən alternativ: JSONL.
- Səbəb: Mənim ölçmələrimdə JSONL 101.31 MB, Zstd isə 5.03 MB olmuşdur. Zstd daha kiçik ölçü və daha sürətli oxuma göstərmişdir.