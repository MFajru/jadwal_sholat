import requests
import json
import os
from province import provinsi
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
import threading

lock = threading.Lock()

cookies = {
    "PHPSESSID": "n86kotef5r4vnp055thfgjb066",
    "cookiesession1": "678B29A1EDBD6EB45DE528BA0D3DB771",
    "_ga": "GA1.1.1056481412.1759223391",
    "bimasislam_session": "a%3A5%3A%7Bs%3A10%3A%22session_id%22%3Bs%3A32%3A%220cbfb7dfbebe87c46d30f5a0b6cc79c6%22%3Bs%3A10%3A%22ip_address%22%3Bs%3A12%3A%2210.11.11.123%22%3Bs%3A10%3A%22user_agent%22%3Bs%3A111%3A%22Mozilla%2F5.0+%28Windows+NT+10.0%3B+Win64%3B+x64%29+AppleWebKit%2F537.36+%28KHTML%2C+like+Gecko%29+Chrome%2F140.0.0.0+Safari%2F537.36%22%3Bs%3A13%3A%22last_activity%22%3Bi%3A1759504083%3Bs%3A9%3A%22user_data%22%3Bs%3A0%3A%22%22%3B%7Dfd93e8e8bc005479bc61935b403464c4",
    "_ga_W825VCQ3Z3": "GS2.1.s1759504084$o15$g1$t1759504087$j57$l0$h0",
}

headers = {
    "Origin": "https://bimasislam.kemenag.go.id",
    "Referer": "https://bimasislam.kemenag.go.id/",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
}


def get_jadwal_sholat(
    prov_name: str,
    prov_value: str,
    kotakab_value: str,
    kotakab_name: str,
    year: int,
    month: int,
):
    data = {
        "x": prov_value,
        "y": kotakab_value,
        "bln": month,
        "thn": year,
    }
    response = requests.post(
        "https://bimasislam.kemenag.go.id/ajax/getShalatbln",
        cookies=cookies,
        headers=headers,
        data=data,
    )
    response_json = response.json()

    if response_json["status"] == "Illegal key":
        print("Illegal key, session is out")
        return
    prov_folder_name = f"{'_'.join(prov_name.split())}"
    kotakab_folder_name = f"{'_'.join(kotakab_name.split())}"
    filename = f"scrapped_data/jadwal_sholat_json/{prov_folder_name}/{kotakab_folder_name}/jadwal_sholat_bulan_{month}_{year}.json"
    with lock:
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, "w") as f:
            f.write(json.dumps(response_json, indent=2))

        print(
            f"jadwal sholat provinsi {prov_name} kota/kabupaten {kotakab_name} month {month} created"
        )


def write_prov_kotaKab():
    results = []

    for prov in provinsi:
        print(f"processing to get kota/kabupaten data of {prov['name']}")
        kotaKab = []
        data = {
            "x": prov["value"],
        }
        response = requests.post(
            "https://bimasislam.kemenag.go.id/ajax/getKabkoshalat",
            cookies=cookies,
            headers=headers,
            data=data,
        )

        response_soup = BeautifulSoup(response.text, "html.parser")

        for opt in response_soup.find_all("option"):
            value = opt.get("value")
            name = opt.text.strip()

            if value:
                kotaKab.append({"name": name, "value": value})

        results.append(
            {"provinsi": prov["name"], "prov_value": prov["value"], "kotaKab": kotaKab}
        )

    with open("scrapped_data/kotaKab.json", "w") as file:
        file.write(json.dumps(results, indent=2))


def get_all_prov_jadwal_sholat():
    YEAR = 2025
    with open("scrapped_data/prov_kotaKab.json") as prov_kotaKab:
        loaded_data = json.load(prov_kotaKab)

    params = []

    for prov in loaded_data:
        for kotaKab in prov["kotaKab"]:
            MONTH = 1
            while MONTH <= 12:
                params.append(
                    (
                        prov["provinsi"],
                        prov["provValue"],
                        kotaKab["value"],
                        kotaKab["name"],
                        YEAR,
                        MONTH,
                    )
                )
                MONTH += 1

    with ThreadPoolExecutor(max_workers=20) as executor:
        executor.map(lambda args: get_jadwal_sholat(*args), params)


if __name__ == "__main__":
    get_all_prov_jadwal_sholat()
