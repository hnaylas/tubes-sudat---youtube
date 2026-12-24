from video import load_videos, save_videos, find_video, add_new_video
from playlist import Playlist


try:
    from history import WatchHistory
except ImportError:
    WatchHistory = None
try:
    import recommendation
except ImportError:
    recommendation = None
try:
    import analytics
except ImportError:
    analytics = None

videos = load_videos()
playlist = Playlist()
history = WatchHistory() if WatchHistory else None


def input_angka(pesan):
    try:
        return int(input(pesan))
    except ValueError:
        print("Harus berupa angka.")
        return None


def pilih_video():
    id = input("ID video (Enter = batal): ").strip().upper()
    if id == "":
        return None

    video = find_video(videos, id)
    if video is None:
        print("Video tidak ditemukan.")
    return video


def putar(video):
    if video is None:
        print("Tidak ada video.")
        return
    video.views += 1
    save_videos(videos)
    print(f"Memutar: {video.title} ({video.url})")
    if history:
        history.add_history(video)


def menu_library():
    while True:
        print("\n--- VIDEO LIBRARY ---")
        print("1.Lihat video  2.Tambah video  3.Putar video  0.Kembali")
        p = input("Pilih: ")
        if p == "1":
            for v in videos:
                print(v)
        elif p == "2":
            judul = input("Judul (Enter = batal): ").strip()
            if judul == "":
                continue
            kategori = input("Kategori (Enter = batal): ").strip().title()
            if kategori == "":
                continue
            url = input("URL: ").strip()
            print("Ditambahkan:", add_new_video(videos, judul, kategori, url))
        elif p == "3":
            video = pilih_video()
            if video:
                putar(video)
        elif p == "0":
            break


def menu_playlist():
    while True:
        print("\n--- PLAYLIST ---")
        print("1.Tambah 2.Hapus 3.Tampilkan 4.Putar 5.Next 6.Previous 7.Pindah 0.Kembali")
        p = input("Pilih: ")
        if p == "1":
            video = pilih_video()
            if video:
                print("Ditambahkan." if playlist.add_video(video) else "Sudah ada di playlist.")
        elif p == "2":
            id = input("ID video: ").strip().upper()
            print("Dihapus." if playlist.delete_video(id) else "Tidak ada di playlist.")
        elif p == "3":
            playlist.display_playlist()
        elif p == "4":
            putar(playlist.current_video())
        elif p == "5":
            video = playlist.next_video()
            putar(video) if video else print("Sudah di akhir playlist.")
        elif p == "6":
            video = playlist.previous_video()
            putar(video) if video else print("Sudah di awal playlist.")
        elif p == "7":
            id = input("ID video: ").strip().upper()
            posisi = input_angka("Posisi baru: ")
            berhasil = posisi is not None and playlist.move_video(id, posisi)
            print("Dipindahkan." if berhasil else "ID atau posisi tidak valid.")
        elif p == "0":
            break


def menu_history():
    if not history:
        print("Modul history.py belum tersedia.")
        return
    print("\n1.Riwayat 2.Hapus riwayat 3.Next 4.Previous 5.Tambah Watch Later 6.Lihat Watch Later")
    p = input("Pilih: ")
    if p == "1":
        history.display_history()
    elif p == "2":
        id = input("ID video: ").strip().upper()
        history.delete_history(id)
    elif p == "3":
        print(history.next_history())
    elif p == "4":
        print(history.previous_history())
    elif p == "5":
        video = pilih_video()
        if video:
            history.add_watch_later(video)
    elif p == "6":
        history.display_watch_later()


def menu_recommendation():
    if not recommendation:
        print("Modul recommendation.py belum tersedia.")
        return
    recommendation.menu(videos, pilih_video)


def menu_analytics():
    if not analytics:
        print("Modul analytics.py belum tersedia.")
        return
    analytics.show_analytics(videos)
    analytics.plot_views(videos)
    analytics.plot_categories(videos)


def main():
    menu = {"1": menu_library, "2": menu_playlist, "3": menu_history,
            "4": menu_recommendation, "5": menu_analytics}
    while True:
        print("\n=== YOUTUBE MINI ===")
        print("1. Video Library\n2. My Playlist\n3. History & Watch Later")
        print("4. Rekomendasi\n5. Analytics\n0. Keluar")
        p = input("Pilih: ")
        if p == "0":
            break
        if p in menu:
            menu[p]()
        else:
            print("Pilihan tidak ada.")


if __name__ == "__main__":
    main()