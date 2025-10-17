import os
import pandas as pd
import psycopg2
from datetime import datetime

connection = psycopg2.connect(
    database="prayer-app",
    user="postgres",
    password="password",
    host="localhost",
    port=5432,
)
cursor = connection.cursor()

# insert provinsi dan kota kabupaten
path_prov_kotaKab = (
    "D:\\coding\\python\\scrape-jadwal-shalat\\scrapped_data\\prov_kotaKab.json"
)
with open(path_prov_kotaKab) as f:
    df = pd.read_json(f)


for i in range(len(df)):
    cursor.execute("insert into province values (%s, %s)", (i + 1, df["provinsi"][i]))
    print(df["provinsi"][i])
connection.commit()
connection.close()


# insert jadwal sholat

# base_dir = os.fsencode(
#     "D:\\coding\\python\\scrape-jadwal-shalat\\scrapped_data\\jadwal_sholat_json"
# )

# test_path = "D:\\coding\\python\\scrape-jadwal-shalat\\scrapped_data\\jadwal_sholat_json\\ACEH\\KAB._ACEH_BARAT\\jadwal_sholat_bulan_1_2025.json"

# arrProvinceKotaKab = []

# for dir in os.listdir(base_dir):
#     for sub_dir in os.listdir(f"{os.fsdecode(base_dir)}\\{os.fsdecode(dir)}"):
#         print(sub_dir)


# with open(test_path) as f:
#     df = pd.read_json(f)

# arr_data_keys = df["data"].keys()
# arr_jadwal_keys = [
#     "tanggal",
#     "imsak",
#     "subuh",
#     "terbit",
#     "dhuha",
#     "dzuhur",
#     "ashar",
#     "maghrib",
#     "isya",
# ]

# for idx, key in enumerate(arr_data_keys):
#     sql_insert = (
#         "insert into jadwalsholat values (%s, 1, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
#     )
#     cursor.execute(
#         sql_insert,
#         (
#             idx + 1,
#             key.date(),
#             datetime.strptime(df["data"][key]["imsak"], "%H:%M").time(),
#             datetime.strptime(df["data"][key]["subuh"], "%H:%M").time(),
#             datetime.strptime(df["data"][key]["terbit"], "%H:%M").time(),
#             datetime.strptime(df["data"][key]["dhuha"], "%H:%M").time(),
#             datetime.strptime(df["data"][key]["dzuhur"], "%H:%M").time(),
#             datetime.strptime(df["data"][key]["ashar"], "%H:%M").time(),
#             datetime.strptime(df["data"][key]["maghrib"], "%H:%M").time(),
#             datetime.strptime(df["data"][key]["isya"], "%H:%M").time(),
#         ),
#     )

# connection.commit()
# print("insert successfull")
# connection.close()
