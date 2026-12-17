import csv
import os

FILE_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "videos.csv")
KOLOM = ["id", "title", "category", "url", "views"]

# ========== ISI DATASET DI SINI (MULAI) ==========
# Format: (id, judul, kategori, url)
DATA_AWAL = [
    ('HAS01', 'KOMPE BANGET, SEMUA KITA RATAIN!! - R.E.P.O Indonesia', 'Game', 'https://youtu.be/GLyGidEwWrw?si=pg1TkGWzVXYo4ELk'),
    ('HAS02', 'UPDATE MOBIL BARU DAN SENJATA MAKIN SAKIT!!! - Make Way Indonesia', 'Game', 'https://youtu.be/dtwjREMRq2Q?si=DJWGhSbCrDlnVyFJ'),
    ('HAS03', 'TREASURE - SHOCK M/V', 'Musik', 'https://youtu.be/u_hpZueWI9g?si=TaEfbl7B7ba-FvzB'),
    ('HAS04', '[PANDAVVA] SECRET ANSWER - XYZ [COVER]', 'Musik', 'https://youtu.be/594iHC3djgk?si=Ira_ZUaz_6I0C5yr'),
    ('HAS05', 'ADA AJA KELAKUAN TEMEN GUA!! - Human Fall Flat', 'Game', 'https://youtu.be/uBJUa7RleoA?si=SdXT5sJIE_nXCpWW'),
    ('HAS06', 'Oreo Choco Waffle - Korean Street Food', 'Kuliner', 'https://youtu.be/kGcOzo2nSN8?si=JwpGAt9L0A3PrJGl'),
    ('HAS07', 'Japanese Food - Ice Cream Rolls', 'Kuliner', 'https://youtu.be/-PXM8qqOTNI?si=0z2aBLzI3f8FZ3Om'),
    ('HAS08', 'I Want It That Way - Backstreet Boys (TNF COVER)', 'Musik', 'https://youtu.be/gxwb-6VknXM?si=atvBUwuxs3SPoGZ_'),
    ('HAS09', 'Metal Cardbot', 'Animasi', 'https://youtu.be/IM2IeAxo8TM?si=2JuJXXm7c3TYWR56'),
    ('HAS10', 'SATU VIDEO PANTOMIM!! - Big Walk Indonesia', 'Game', 'https://youtu.be/vV5VaNQAjj4?si=bGhRD-YJfk3co_Yn'),
    ('HAS11', 'Upin & Ipin - Masak Ikan Bakar', 'Animasi', 'https://youtu.be/I9vk-nn-IHI?is=FL_m0eqkg5WUJJqB'),
    ('HAS12', 'Mendadak Berduit - Tekotok', 'Animasi', 'https://youtu.be/DKD1VpMIkE4?is=xEvpK5xZS3cBvWVQ'),
    ('HAS13', 'Pertemuan Bersejarah dr.Tirta dan dr.Gia - Podcast Raditya Dika', 'Podcast', 'https://youtu.be/dSq0Z5XpoLc?is=RGnThDUI5ahvlEIu'),
    ('HAS14', 'Empat Teman Datang Bawa Parfum - Podcast Raditya Dika', 'Podcast', 'https://youtu.be/WxFliJRKMZk?is=4a1nB0CPJndTQ_vf'),
    ('HAS15', 'Podcast Keluarga Artis Ep.28 - Lagi-lagi Circle Artisnya Mario', 'Podcast', 'https://youtu.be/SJaBBXDEjH8?is=qM_tqtUtIqOsaeyR'),
    ('HAS16', 'The Gifted - Series Thailand', 'Film', 'https://youtu.be/fwNfV6A1jn8?is=yLb81GdNShA8FGVN'),
    ('HAS17', 'Home School - Series Thailand', 'Film', 'https://youtu.be/2To1sjuVfr8?is=uJTi1FEbgg_Ha82K'),
    ('HAS18', 'Resto Chinese Food - Tzuyang', 'Kuliner', 'https://youtu.be/8tI67OI174I?is=H-x-C5Caykb_tXyt'),
    ('HAS19', 'Dahlia - Sadewok ft. Retianade (Official Video)', 'Musik', 'https://youtu.be/7-6zKnLlt8Q?is=fvM5m2Bi0fCIDfYp'),
    ('HAS20', 'GuyonWaton x Denny Caknan - Sanes (Official Video)', 'Musik', 'https://youtu.be/_1UlylSfSTk?is=D-MrdSTBt_Enp-bo'),
    ('HAS21', 'Barbie & Her Sister In A Pony Tale', 'Animasi', 'https://youtu.be/w9jwdrbYpEM?si=ER36--66z0Byy21g'),
    ('HAS22', 'Popular Street Food', 'Kuliner', 'https://youtu.be/WB-yze4DuWw?si=ButZ-bHm-68LX_kp'),
    ('HAS23', 'Working Hard at Cafee Today', 'Kuliner', 'https://youtu.be/raxtf3UTnyo?si=1NU4tdoEkpM8RWJe'),
    ('HAS24', '3726mdpl with you', 'Vlog', 'https://youtu.be/tBXSY_vAD1k?si=O6pxjKG7bnT5EsZ1'),
    ('HAS25', 'Merry Christmas, Please Don’t Call', 'Music', 'https://youtu.be/e3nVj_0QSf8?si=AslIVqppt-K8pfCT'),
    ('HAS26', 'Chase Atlantic', 'Music', 'https://youtu.be/ukBpFUkrFbs?si=HtAw4gOWs7mDcM5y'),
    ('HAS27', 'Ariana Grande - Late Night Playlist', 'Music', 'https://youtu.be/j6GioRuQtoQ?si=ETtBB9t-CVmEvKO8'),
    ('HAS28', "I'm A Bali Girl", 'Vlog', 'https://youtu.be/dmArJemQLaM?si=CJXQvwEYGmCohr-A'),
    ('HAS29', '24 Jam Gaboleh Ngomong "Yabai", "Ok", dll', 'Vlog', 'https://youtu.be/Y7jQovKCJSE?si=Gn3nTLMC4KNySNi7'),
    ('HAS30', 'Apa Itu Teori Multiverse', 'Knowledge', 'https://youtu.be/2FhAZ5vk09Y?si=pQWMLFrZCWkndBsM'),
]
# ========== ISI DATASET DI SINI (SELESAI) ==========


class Video:
    def __init__(self, id, title, category, url, views=0):
        self.id = id
        self.title = title
        self.category = category
        self.url = url
        self.views = views

    def __str__(self):
        return f"[{self.id}] {self.title} | {self.category} | {self.views} views"


def load_videos(path=FILE_CSV):
    """Membaca CSV menjadi list berisi objek Video."""
    # CSV belum ada: buat dari list DATA_AWAL
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        save_videos([Video(*data) for data in DATA_AWAL], path)

    videos = []
    with open(path, newline="", encoding="utf-8") as f:
        for b in csv.DictReader(f):
            videos.append(Video(b["id"], b["title"], b["category"],
                                b["url"], int(b["views"])))
    return videos


def save_videos(videos, path=FILE_CSV):
    """Menyimpan data video (termasuk views) ke CSV."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(KOLOM)
        for v in videos:
            w.writerow([v.id, v.title, v.category, v.url, v.views])


def find_video(videos, id):
    """Mengembalikan objek Video dengan ID tersebut, atau None."""
    for v in videos:
        if v.id == id:
            return v
    return None


def add_new_video(videos, title, category, url):
    """Menambah video baru ke library."""
    id_baru = max((int(v.id[3:]) for v in videos), default=0) + 1
    video = Video(f"HAS{id_baru:02d}", title, category, url)
    videos.append(video)
    save_videos(videos)
    return video