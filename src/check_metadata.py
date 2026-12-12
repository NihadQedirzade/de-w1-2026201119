import pyarrow.parquet as pq

file = "sales_zstd.parquet"

parquet_file = pq.ParquetFile(file)

print("Sətir sayı:", parquet_file.metadata.num_rows)
print("Row groups:", parquet_file.metadata.num_row_groups)
print("Sıxışdırma və metadata:")
print(parquet_file.metadata)