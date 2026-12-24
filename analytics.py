import matplotlib.pyplot as plt
import os

def show_analytics(videos):
    if len(videos) == 0:
        print("Belum ada data video!")
        return

    jumlah_video = len(videos)
    total_views = 0

    jumlah_per_kategori = {}
    views_per_kategori = {}

    # menghitung jumlah views dn jumlah video tiap kategori
    for video in videos:
        total_views += video.views

        if video.category not in jumlah_per_kategori:
            jumlah_per_kategori[video.category] = 0
            views_per_kategori[video.category] = 0

        jumlah_per_kategori[video.category] += 1
        views_per_kategori[video.category] += video.views

    # mencari video dg views terbanyak
    video_terpopuler = videos[0]
    for video in videos:
        if video.views > video_terpopuler.views:
            video_terpopuler = video

    # mencari kategori dg jumlah video terbanyak
    kategori_jumlah_terbanyak = max(
        jumlah_per_kategori,
        key=jumlah_per_kategori.get
    )

    # mencari kategori dg total views terbanyak
    kategori_views_terbanyak = max(
        views_per_kategori,
        key=views_per_kategori.get
    )

    print("\n========== ANALISIS VIDEO ==========")
    print("Jumlah seluruh video :", jumlah_video)
    print("Total seluruh views  :", total_views)

    print("\nVideo dengan views terbanyak:")
    print(video_terpopuler.title)
    print("Total views :", video_terpopuler.views)

    print("\nKategori dengan jumlah video terbanyak:")
    print(kategori_jumlah_terbanyak)
    print("Jumlah video :", jumlah_per_kategori[kategori_jumlah_terbanyak])

    print("\nKategori dengan total views terbanyak:")
    print(kategori_views_terbanyak)
    print("Total views :", views_per_kategori[kategori_views_terbanyak])


# grafik 10 video views tertinggi
def plot_views(videos):
    if len(videos) == 0:
        print("Belum ada data untuk membuat grafik! Masukkan kumpulan videomu!")
        return

    # mengurutkan dr jumlah views
    video_terurut = sorted(
        videos,
        key=lambda video: video.views,
        reverse=True
    )

    video_teratas = video_terurut[:10]
    judul_video = []
    jumlah_views = []
    for video in video_teratas:
        judul_video.append(video.title)
        jumlah_views.append(video.views)

    # membuat folder output jika belum tersedia
    os.makedirs("output", exist_ok=True)

    plt.figure(figsize=(12, 6))
    plt.barh(judul_video[::-1], jumlah_views[::-1])
    plt.title("10 Video dengan Views Terbanyak")
    plt.xlabel("Jumlah Views")
    plt.ylabel("Judul Video")
    plt.tight_layout()
    plt.savefig("output/grafik_views.png")
    plt.show()
    plt.close()


# buat 2 grafik
# 1. jumlah video per kategori
# 2. total views per kategori
def plot_categories(videos):
    if len(videos) == 0:
        print("Belum ada data untuk membuat grafik!")
        return

    jumlah_per_kategori = {}
    views_per_kategori = {}

    for video in videos:
        if video.category not in jumlah_per_kategori:
            jumlah_per_kategori[video.category] = 0
            views_per_kategori[video.category] = 0

        jumlah_per_kategori[video.category] += 1
        views_per_kategori[video.category] += video.views

    kategori = list(jumlah_per_kategori.keys())
    jumlah_video = list(jumlah_per_kategori.values())
    total_views = list(views_per_kategori.values())

    # membuat folder output jika belum tersedia
    os.makedirs("output", exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # jumlah video
    axes[0].bar(kategori, jumlah_video)
    axes[0].set_title("Jumlah Video per Kategori")
    axes[0].set_xlabel("Kategori")
    axes[0].set_ylabel("Jumlah Video")
    axes[0].tick_params(axis="x", rotation=45)

    # total views
    axes[1].bar(kategori, total_views)
    axes[1].set_title("Total Views per Kategori")
    axes[1].set_xlabel("Kategori")
    axes[1].set_ylabel("Total Views")
    axes[1].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("output/grafik_kategori.png")
    plt.show()
    plt.close()