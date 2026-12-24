import math
import os

# graph = { "HAS01": [video tetangga, ...], ... }
def add_vertex(graph, video):
    if video.id not in graph:
        graph[video.id] = []


# menghubungkan 2 video (dua arah)
def add_edge(graph, video1, video2):
    if video1.id == video2.id:
        return False
    if video2 in graph[video1.id]:
        return False 
    graph[video1.id].append(video2)
    graph[video2.id].append(video1)
    return True


# menghapus hubungan antara 2 video
def remove_edge(graph, video_id1, video_id2):
    if video_id1 not in graph or video_id2 not in graph:
        return False

    for video in graph[video_id1]:
        if video.id == video_id2:
            graph[video_id1].remove(video)
            break
    else:
        return False

    for video in graph[video_id2]:
        if video.id == video_id1:
            graph[video_id2].remove(video)
            break

    return True


# memasukkan video yang belum ada, lalu hubungkan yang sekategori
def update_graph(graph, videos):
    for video in videos:
        if video.id not in graph:
            add_vertex(graph, video)
            for lain in videos:
                if lain.id in graph and lain.category.lower() == video.category.lower():
                    add_edge(graph, video, lain)


def build_graph(videos):
    graph = {}
    update_graph(graph, videos)
    return graph


def get_recommendations(graph, video_id):
    if video_id not in graph:
        return []
    return graph[video_id]


# tampilan
def display_graph(graph):
    print("\n===== HUBUNGAN GRAPH VIDEO =====")
    for video_id in graph:
        print("\n" + video_id)
        if len(graph[video_id]) == 0:
            print("  Tidak memiliki hubungan")
        else:
            for video in graph[video_id]:
                print("  +--", video.id, "-", video.title)


# kotak-kotak: daftar video ke bawah, tetangganya ke samping
def display_boxes(graph, video_ids):
    for nomor, video_id in enumerate(video_ids):
        garis = "+-------+"
        isi = "| " + video_id + " |"

        for video in graph[video_id]:
            garis += "   +-------+"
            isi += "-->| " + video.id + " |"

        print(garis)
        print(isi)
        print(garis)

        if nomor < len(video_ids) - 1:
            print("    |")
            print("    v")


# simpul dan garis, dikelompokkan per kategori
def plot_graph(graph, videos):
    import matplotlib.pyplot as plt

    # catat nama-nama kategori
    daftar_kategori = []
    for video in videos:
        if video.category not in daftar_kategori:
            daftar_kategori.append(video.category)

    plt.figure(figsize=(14, 8))
    posisi = {}

    # gambar simpul, satu lingkaran untuk tiap kategori
    for nomor in range(len(daftar_kategori)):
        kategori = daftar_kategori[nomor]

        # titik tengah kelompok (4 kelompok per baris)
        tengah_x = (nomor % 4) * 3
        tengah_y = -(nomor // 4) * 3

        anggota = []
        for video in videos:
            if video.category == kategori:
                anggota.append(video.id)

        for i in range(len(anggota)):
            sudut = 2 * math.pi * i / len(anggota)
            x = tengah_x + math.cos(sudut)
            y = tengah_y + math.sin(sudut)
            posisi[anggota[i]] = (x, y)

        plt.text(tengah_x, tengah_y + 1.3, kategori, ha="center")

        # warna otomatis beda tiap kategori
        daftar_x = [posisi[id][0] for id in anggota]
        daftar_y = [posisi[id][1] for id in anggota]
        plt.scatter(daftar_x, daftar_y, s=900, zorder=2)

    # tulis ID di dalam simpul
    for id in posisi:
        x, y = posisi[id]
        plt.text(x, y, id, ha="center", va="center", fontsize=8, zorder=3)

    # gambar garis antar video yang terhubung
    for id in graph:
        for tetangga in graph[id]:
            x1, y1 = posisi[id]
            x2, y2 = posisi[tetangga.id]
            plt.plot([x1, x2], [y1, y2], color="lightgray", zorder=1)

    plt.axis("equal")
    plt.axis("off")
    os.makedirs("output", exist_ok=True)
    plt.savefig("output/graph_rekomendasi.png")
    plt.show()
    plt.close()


# menuuuuu
graph_utama = {}
def menu(videos, pilih_video):
    update_graph(graph_utama, videos)
    while True:
        print("\n--- REKOMENDASI (GRAPH) ---")
        print("1.Rekomendasi  2.Tambah edge  3.Hapus edge")
        print("4.Tampilan graf sesuai kategori  5.Tampilan seluruh graf  0.Kembali")
        pilihan = input("Pilih: ")

        if pilihan == "1":
            video = pilih_video()
            if video:
                hasil = get_recommendations(graph_utama, video.id)
                if len(hasil) == 0:
                    print("Belum ada rekomendasi")
                for tetangga in hasil:
                    print(tetangga)

        elif pilihan == "2" or pilihan == "3":
            print("Masukkan 2 video")
            video1 = pilih_video()
            video2 = pilih_video()
            if video1 is None or video2 is None:
                continue

            if pilihan == "2":
                if add_edge(graph_utama, video1, video2):
                    print("Edge ditambahkan")
                else:
                    print("Gagal: video sama atau sudah terhubung!")
            else:
                if remove_edge(graph_utama, video1.id, video2.id):
                    print("Edge dihapus")
                else:
                    print("Kedua video tidak terhubung!")

        elif pilihan == "4":
            # daftar kategori diambil otomatis dari data video
            daftar_kategori = []
            for video in videos:
                if video.category not in daftar_kategori:
                    daftar_kategori.append(video.category)

            for nomor in range(len(daftar_kategori)):
                print(nomor + 1, daftar_kategori[nomor])

            angka = input("Nomor kategori (Enter = batal): ").strip()
            if angka == "":
                continue
            if not angka.isdigit() or not 1 <= int(angka) <= len(daftar_kategori):
                print("Nomor tidak ada!")
                continue

            kategori = daftar_kategori[int(angka) - 1]
            video_ids = []
            for video in videos:
                if video.category == kategori:
                    video_ids.append(video.id)
            display_boxes(graph_utama, video_ids)

            # gambar graf yang ada simpul di kategori ini
            anggota = []
            for video in videos:
                if video.category == kategori:
                    anggota.append(video)

            graf_kecil = {}
            for id in video_ids:
                graf_kecil[id] = []
                for tetangga in graph_utama[id]:
                    if tetangga.id in video_ids:
                        graf_kecil[id].append(tetangga)
            plot_graph(graf_kecil, anggota)

        elif pilihan == "5":
            plot_graph(graph_utama, videos)

        elif pilihan == "0":
            break