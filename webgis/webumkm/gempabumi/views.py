
import requests

from django.shortcuts import render
from django.utils import timezone


def gempabumi(request):

    url = "https://data.bmkg.go.id/DataMKG/TEWS/gempaterkini.json"

    gempa = []
    error = None

    try:
        # Mengambil data JSON dari BMKG
        response = requests.get(url, timeout=20)
        response.raise_for_status()

        hasil = response.json()

        data_gempa = hasil["Infogempa"]["gempa"]

        # Mengolah setiap data gempa
        for item in data_gempa:

            # Mengambil koordinat latitude dan longitude
            koordinat = item["Coordinates"].split(",")

            latitude = float(koordinat[0])
            longitude = float(koordinat[1])

            # Mengubah kedalaman menjadi angka
            kedalaman = float(
                item["Kedalaman"].replace(" km", "")
            )

            # Mengubah magnitude menjadi angka
            magnitude = float(item["Magnitude"])

            # Kategori dan warna berdasarkan kedalaman
            if kedalaman < 70:
                kategori = "Dangkal"
                warna = "#ef4444"

            elif kedalaman <= 300:
                kategori = "Menengah"
                warna = "#f59e0b"

            else:
                kategori = "Dalam"
                warna = "#16a34a"

            # Warna berdasarkan magnitude
            if magnitude >= 6:
                kelas_magnitude = "#f59e0b"

            elif magnitude >= 5.3:
                kelas_magnitude = "#16a34a"

            else:
                kelas_magnitude = "#dc2626"

            # Menyimpan data gempa
            gempa.append({

                "tanggal": item["Tanggal"],
                "jam": item["Jam"],

                "latitude": latitude,
                "longitude": longitude,

                "lintang": item["Lintang"],
                "bujur": item["Bujur"],

                "magnitude": magnitude,
                "kedalaman": kedalaman,

                "wilayah": item["Wilayah"],
                "potensi": item["Potensi"],

                "kategori": kategori,
                "warna": warna,
                "kelas_magnitude": kelas_magnitude,

            })

    except (requests.RequestException, ValueError, KeyError) as e:

        error = str(e)

    # Data yang dikirim ke template
    context = {

        "gempa": gempa,

        "jumlah_gempa": len(gempa),

        "waktu_update": timezone.localtime().strftime(
            "%H:%M:%S"
        ),

        "error": error,

    }

    return render(
        request,
        "gempabumi/gempa.html",
        context
    )
