"""Cek versi terbaru di GitHub (v1.9).

Saat aplikasi dibuka dan perangkat terhubung ke internet, CekPembaruan bertanya ke
GitHub versi rilis terbaru. Pengecekan berjalan di thread latar belakang sehingga game
tidak pernah menunggu. Tanpa internet, GitHub lambat, atau jawaban aneh: tidak terjadi
apa-apa (game tetap 100% bisa dimainkan offline). Pop-up hanya muncul bila versi di
GitHub LEBIH BARU dari versi yang terpasang; bila sama (atau lebih lama), diam saja.
Yang dikirim ke GitHub hanya nama aplikasi dan nomor versinya, tanpa data pemain.
"""
import json
import re
import threading

URL_API_RILIS = "https://api.github.com/repos/FazaRizkyA/ular-tangga-kuis/releases/latest"
URL_HALAMAN_RILIS = "https://github.com/FazaRizkyA/ular-tangga-kuis/releases/latest"
BATAS_WAKTU = 6  # detik


def urai_versi(teks):
    """'v1.9' / '1.9' / 'V1.10.2' -> (1, 9) / (1, 9) / (1, 10, 2). Tidak valid -> None."""
    if not isinstance(teks, str):
        return None
    m = re.fullmatch(r"\s*[vV]?(\d+(?:\.\d+)*)\s*", teks)
    if not m:
        return None
    angka = [int(x) for x in m.group(1).split(".")]
    while len(angka) > 1 and angka[-1] == 0:  # 1.9.0 sama dengan 1.9
        angka.pop()
    return tuple(angka)


def lebih_baru(versi_github, versi_terpasang):
    """True hanya bila versi GitHub benar-benar lebih tinggi (1.10 > 1.9)."""
    a, b = urai_versi(versi_github), urai_versi(versi_terpasang)
    return a is not None and b is not None and a > b


def ambil_dari_github(versi_terpasang, url=URL_API_RILIS, batas_waktu=BATAS_WAKTU):
    """Meminta data rilis terbaru dari GitHub. Mengembalikan teks JSON (atau melempar exception)."""
    import ssl
    import urllib.request

    try:
        import certifi  # APK Android: Python tidak membawa daftar sertifikat sendiri
        konteks = ssl.create_default_context(cafile=certifi.where())
    except Exception:
        konteks = ssl.create_default_context()  # Windows: memakai sertifikat sistem
    minta = urllib.request.Request(url, headers={
        "User-Agent": f"UlarTanggaKuis/{versi_terpasang}",
        "Accept": "application/vnd.github+json",
    })
    with urllib.request.urlopen(minta, timeout=batas_waktu, context=konteks) as jawab:
        return jawab.read(200_000).decode("utf-8")


class CekPembaruan:
    """Mengecek rilis terbaru sekali, di latar belakang.

    ENCAPSULATION: hasil disimpan private dan hanya bisa dibaca lewat property.
    Fungsi pengambil data bisa diganti (parameter `ambil`) agar bisa diuji tanpa internet.
    """

    def __init__(self, versi_terpasang, ambil=ambil_dari_github):
        self.__versi_terpasang = versi_terpasang
        self.__ambil = ambil
        self.__versi_github = None
        self.__ada_pembaruan = False
        self.__selesai = False
        self.__pesan = "belum dicek"
        self.__thread = None

    # ------------------------------------------------------------ getter
    @property
    def selesai(self):
        return self.__selesai

    @property
    def ada_pembaruan(self):
        return self.__ada_pembaruan

    @property
    def versi_github(self):
        return self.__versi_github

    @property
    def versi_terpasang(self):
        return self.__versi_terpasang

    @property
    def pesan(self):
        return self.__pesan

    # ------------------------------------------------------------ proses
    def mulai(self):
        """Menjalankan pengecekan di thread daemon (tidak menahan aplikasi saat ditutup)."""
        if self.__thread is None:
            self.__thread = threading.Thread(target=self.cek, name="cek-pembaruan", daemon=True)
            self.__thread.start()

    def tunggu(self, detik=None):
        if self.__thread is not None:
            self.__thread.join(detik)

    def cek(self):
        """Satu kali pengecekan. Semua kegagalan ditelan: game tidak boleh terganggu."""
        try:
            data = json.loads(self.__ambil(self.__versi_terpasang))
            tag = data.get("tag_name") if isinstance(data, dict) else None
            if urai_versi(tag) is None:
                self.__pesan = f"jawaban GitHub tidak dikenali: {tag!r}"
            else:
                self.__versi_github = tag.strip().lstrip("vV")
                self.__ada_pembaruan = lebih_baru(tag, self.__versi_terpasang)
                self.__pesan = (f"versi baru {self.__versi_github} tersedia" if self.__ada_pembaruan
                                else f"sudah versi terbaru (GitHub {self.__versi_github})")
        except Exception as e:  # tidak ada internet, timeout, SSL, JSON rusak, dll.
            self.__pesan = f"tidak bisa dicek ({type(e).__name__})"
        finally:
            self.__selesai = True
        return self.__ada_pembaruan


def buka_halaman(url=URL_HALAMAN_RILIS):
    """Membuka halaman unduhan di browser. Android lewat Intent, PC lewat webbrowser."""
    try:
        from jnius import autoclass  # hanya ada di APK Android

        Intent = autoclass("android.content.Intent")
        Uri = autoclass("android.net.Uri")
        aktivitas = autoclass("org.kivy.android.PythonActivity").mActivity
        aktivitas.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)))
        return True
    except Exception:
        pass
    try:
        import webbrowser

        return bool(webbrowser.open(url))
    except Exception:
        return False
