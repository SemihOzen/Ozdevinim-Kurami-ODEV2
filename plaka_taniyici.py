import string


class PlakaTaniyiciTM:

    def __init__(self, plaka_girdisi):
        self.plaka_girdisi = plaka_girdisi
        # 1. Turing Makinesi bant yapısı
        # Girdiyi bant üzerine yerleştiriyoruz. Sağa yeterli Blank (_) ekliyoruz.
        # Alfabe A-Z içerdiği için 'B' harfiyle çakışmaması adına boş hücreleri '_' (alt çizgi) ile temsil ediyoruz.
        self.bant = list(plaka_girdisi + "_" * 20)
        # 2. Okuma/yazma kafası ilk karaktere bakıyor (indeks 0)
        self.kafa = 0
        # 3. Durum kümesi (Zımnen tanımlı: q0, q1, ..., q7, q_kabul, q_red)
        # 4. Giriş alfabesi (0-9, A-Z)
        self.giris_alfabesi = set(string.digits + string.ascii_uppercase)
        # 5. Bant alfabesi (Giriş alfabesi + Blank '_')
        self.bant_alfabesi = self.giris_alfabesi.union({'_'})
        
        # 7. Başlangıç durumu
        self.durum = 'q0'
        # 6. Geçiş fonksiyonu
        self.gecisler = {}
        self.kural_aciklamalari = {}
        self.adim_sayisi = 0
        self.calisiyor = True
        self.son_hata_aciklamasi = ""

    def kural_ekle(self, mevcut_durum, okunan, yeni_durum, yazilan, hareket, aciklama=""):
        # Alfabe kontrolü
        if okunan not in self.bant_alfabesi or yazilan not in self.bant_alfabesi:
            raise ValueError(f"Kural Hatası: '{okunan}' veya '{yazilan}' bant alfabesinde yok!")
            
        self.gecisler[(mevcut_durum, okunan)] = (yeni_durum, yazilan, hareket)
        if aciklama:
            self.kural_aciklamalari[(mevcut_durum, okunan)] = aciklama

    def adimi_raporla(self, gosterilen_sembol, hareket, aciklama=""):
        print(f"Adım {self.adim_sayisi}:")
        print(f"  Mevcut Durum  : {self.durum}")
        print(f"  Okunan Sembol : {gosterilen_sembol}")
        print(f"  Kafa Hareketi : {hareket}")
        bant_metni = "".join(self.bant).rstrip("_")
        if not bant_metni:
            bant_metni = "[Boş Bant]"
        print(f"  Bant İçeriği  : {bant_metni}")
        # Kafanın konumunu ^ işaretiyle göster (18 karakter ofset)
        print(" " * (self.kafa + 18) + "^")
        if aciklama:
            print(f"  Açıklama      : {aciklama}")
        print("-" * 60)

    def tasarim_raporunu_goster(self):
        print("\n" + "#" * 70)
        print(
            "       TURING MAKİNESİ PLAKA FORMATI TANIYICI (NNLLNNN) RAPORU       "
        )
        print("#" * 70)
        print("Kritik Tasarım Gereksinimleri Durum Geçişleri ile Modellenmiştir:")
        print(
            "  1. Girdi uzunluğu tam olarak 7 karakter olmalıdır (Eksik/Fazla -> RED)."
        )
        print(
            "  2. İlk iki karakter rakam (N), 3. ve 4. karakter büyük harf (L) olmalıdır."
        )
        print("  3. Son üç karakter rakam (N) olmalıdır.")
        print("  4. Beklenen yerde yanlış tipte karakter varsa doğrudan RED.")
        print("  5. Küçük harfler (a-z) kesinlikle kabul edilmez (RED).")
        print("-" * 70)
        print(f"Analiz Edilen Girdi: '{self.plaka_girdisi}'")
        print("#" * 70 + "\n")

    def calistir(self):
        self.tasarim_raporunu_goster()
        print("--- ADIM ADIM SİMÜLASYON ÇIKTISI BAŞLIYOR ---")

        # 8. Kabul durumu ('q_kabul') ve 9. Red durumu ('q_red')
        while self.calisiyor and self.durum not in ['q_kabul', 'q_red']:
            okunan_sembol = self.bant[self.kafa]

            # 5. Bant alfabesi kontrolü (Makine bant üzerinde yabancı bir sembol okursa çöker)
            if okunan_sembol not in self.bant_alfabesi:
                aciklama = f"HATA: Bantta alfabemize (0-9, A-Z) ait olmayan yabancı bir sembol ('{okunan_sembol}') okundu!"
                self.adimi_raporla(okunan_sembol, "Sabit (S)", aciklama)
                self.durum = 'q_red'
                self.son_hata_aciklamasi = aciklama
                break

            # 9. Red durumu (Tanımlı geçiş kuralı yoksa)
            if (self.durum, okunan_sembol) not in self.gecisler:
                # Ekranda okunan sembol '_' ise 'boşluk' olarak belirtelim
                gosterilen_sembol = "boşluk" if okunan_sembol == '_' else okunan_sembol
                aciklama = f"HATA: '{self.durum}' durumunda beklenmeyen veya geçersiz sembol '{gosterilen_sembol}' okundu."
                self.adimi_raporla(gosterilen_sembol, "Sabit (S)", aciklama)
                self.durum = 'q_red'
                self.son_hata_aciklamasi = aciklama
                break

            yeni_durum, yazilan_sembol, hareket = self.gecisler[(
                self.durum, okunan_sembol)]
            aciklama = self.kural_aciklamalari.get((self.durum, okunan_sembol),
                                                   "")

            gosterilen_sembol = "boşluk" if okunan_sembol == '_' else okunan_sembol

            # 10. Her adımda istenen formatta çıktı gösterimi ve kafa konumu göstergesi
            hareket_str = 'Sağ (R)' if hareket == 'R' else ('Sol (L)' if hareket == 'L' else 'Sabit (S)')
            self.adimi_raporla(gosterilen_sembol, hareket_str, aciklama)

            # Durum Red durumuna geçiyorsa döngüyü sonlandır
            if yeni_durum == 'q_red':
                self.son_hata_aciklamasi = aciklama
                self.durum = 'q_red'
                break

            # Bant ve kafa güncellemesi
            self.bant[self.kafa] = yazilan_sembol
            self.durum = yeni_durum

            if hareket == 'R':
                self.kafa += 1
                if self.kafa >= len(self.bant):
                    self.bant.append("_")
            elif hareket == 'L':
                self.kafa -= 1
                if self.kafa < 0:
                    self.bant.insert(0, "_")
                    self.kafa = 0

            self.adim_sayisi += 1

        print("--- SİMÜLASYON TAMAMLANDI ---")
        self.sonucu_yazdir()

    def sonucu_yazdir(self):
        print("\n" + "=" * 60)
        print(
            "                        SONUÇ EKRANI                        "
        )
        print("=" * 60)
        if self.durum == 'q_kabul':
            # 6. Kabul durumuna ulaşılırsa KABUL çıktısı vermelidir
            print("KABUL")
            print("Ayrıntı: Girdi tam olarak NNLLNNN formatına uygundur.")
        else:
            # 7. Herhangi bir hata durumunda RED çıktısı vermelidir
            print("RED")
            hata_nedeni = self.son_hata_aciklamasi if self.son_hata_aciklamasi else "Geçersiz plaka formatı."
            print(f"Ayrıntı: {hata_nedeni}")
        print("=" * 60 + "\n")


def gecis_kurallarini_yukle(tm):
    rakamlar = string.digits  # '0123456789'
    buyuk_harfler = string.ascii_uppercase  # 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    
    # Not: Küçük harfler (a-z) veya özel karakterler TM alfabesine dahil
    # edilmediği için TM bu sembolleri gördüğünde otomatik olarak Red durumuna geçer.

    # ----------------------------------------------------
    # Durum q0 -> İlk karakter RAKAM (N) olmalı
    # ----------------------------------------------------
    for r in rakamlar:
        tm.kural_ekle('q0', r, 'q1', r, 'R', f"1. karakter rakam ('{r}') okundu. Beklenen format sağlandı, q1 durumuna geçiliyor.")
    for bh in buyuk_harfler:
        tm.kural_ekle('q0', bh, 'q_red', bh, 'S', f"HATA: 1. karakter rakam olmalı, ancak harf ('{bh}') okundu.")
    tm.kural_ekle('q0', '_', 'q_red', '_', 'S', "HATA: Eksik karakter. Girdi boş olamaz, plaka tam 7 karakter olmalıdır.")

    # ----------------------------------------------------
    # Durum q1 -> İkinci karakter RAKAM (N) olmalı
    # ----------------------------------------------------
    for r in rakamlar:
        tm.kural_ekle('q1', r, 'q2', r, 'R', f"2. karakter rakam ('{r}') okundu. Beklenen format sağlandı, q2 durumuna geçiliyor.")
    for bh in buyuk_harfler:
        tm.kural_ekle('q1', bh, 'q_red', bh, 'S', f"HATA: 2. karakter rakam olmalı, ancak harf ('{bh}') okundu.")
    tm.kural_ekle('q1', '_', 'q_red', '_', 'S', "HATA: Eksik karakter. Plaka tam 7 karakter olmalıdır (Girdi çok kısa).")

    # ----------------------------------------------------
    # Durum q2 -> Üçüncü karakter BÜYÜK HARF (L) olmalı
    # ----------------------------------------------------
    for bh in buyuk_harfler:
        tm.kural_ekle('q2', bh, 'q3', bh, 'R', f"3. karakter büyük harf ('{bh}') okundu. Beklenen format sağlandı, q3 durumuna geçiliyor.")
    for r in rakamlar:
        tm.kural_ekle('q2', r, 'q_red', r, 'S', f"HATA: 3. karakter büyük harf olmalı, ancak rakam ('{r}') okundu.")
    tm.kural_ekle('q2', '_', 'q_red', '_', 'S', "HATA: Eksik karakter. Plaka tam 7 karakter olmalıdır (Girdi çok kısa).")

    # ----------------------------------------------------
    # Durum q3 -> Dördüncü karakter BÜYÜK HARF (L) olmalı
    # ----------------------------------------------------
    for bh in buyuk_harfler:
        tm.kural_ekle('q3', bh, 'q4', bh, 'R', f"4. karakter büyük harf ('{bh}') okundu. Beklenen format sağlandı, q4 durumuna geçiliyor.")
    for r in rakamlar:
        tm.kural_ekle('q3', r, 'q_red', r, 'S', f"HATA: 4. karakter büyük harf olmalı, ancak rakam ('{r}') okundu.")
    tm.kural_ekle('q3', '_', 'q_red', '_', 'S', "HATA: Eksik karakter. Plaka tam 7 karakter olmalıdır (Girdi çok kısa).")

    # ----------------------------------------------------
    # Durum q4 -> Beşinci karakter RAKAM (N) olmalı
    # ----------------------------------------------------
    for r in rakamlar:
        tm.kural_ekle('q4', r, 'q5', r, 'R', f"5. karakter rakam ('{r}') okundu. Beklenen format sağlandı, q5 durumuna geçiliyor.")
    for bh in buyuk_harfler:
        tm.kural_ekle('q4', bh, 'q_red', bh, 'S', f"HATA: 5. karakter rakam olmalı, ancak harf ('{bh}') okundu.")
    tm.kural_ekle('q4', '_', 'q_red', '_', 'S', "HATA: Eksik karakter. Plaka tam 7 karakter olmalıdır (Girdi çok kısa).")

    # ----------------------------------------------------
    # Durum q5 -> Altıncı karakter RAKAM (N) olmalı
    # ----------------------------------------------------
    for r in rakamlar:
        tm.kural_ekle('q5', r, 'q6', r, 'R', f"6. karakter rakam ('{r}') okundu. Beklenen format sağlandı, q6 durumuna geçiliyor.")
    for bh in buyuk_harfler:
        tm.kural_ekle('q5', bh, 'q_red', bh, 'S', f"HATA: 6. karakter rakam olmalı, ancak harf ('{bh}') okundu.")
    tm.kural_ekle('q5', '_', 'q_red', '_', 'S', "HATA: Eksik karakter. Plaka tam 7 karakter olmalıdır (Girdi çok kısa).")

    # ----------------------------------------------------
    # Durum q6 -> Yedinci karakter RAKAM (N) olmalı
    # ----------------------------------------------------
    for r in rakamlar:
        tm.kural_ekle('q6', r, 'q7', r, 'R', f"7. karakter rakam ('{r}') okundu. 7 karakter başarıyla tarandı, uzunluk kontrolü (q7) için sağa geçiliyor.")
    for bh in buyuk_harfler:
        tm.kural_ekle('q6', bh, 'q_red', bh, 'S', f"HATA: 7. karakter rakam olmalı, ancak harf ('{bh}') okundu.")
    tm.kural_ekle('q6', '_', 'q_red', '_', 'S', "HATA: Eksik karakter. Plaka tam 7 karakter olmalıdır (Girdi çok kısa).")

    # ----------------------------------------------------
    # Durum q7 -> Kabul durumu kontrolü (8. karakter Blank olmalı)
    # ----------------------------------------------------
    tm.kural_ekle('q7', '_', 'q_kabul', '_', 'S', "Girdi sonu (boşluk) doğrulandı. Fazladan karakter yok. Plaka formatı (NNLLNNN) BAŞARIYLA TANINDI.")
    for r in rakamlar:
        tm.kural_ekle('q7', r, 'q_red', r, 'S', f"HATA: Fazladan karakter ('{r}') tespit edildi. Plaka tam olarak 7 karakter olmalıdır.")
    for bh in buyuk_harfler:
        tm.kural_ekle('q7', bh, 'q_red', bh, 'S', f"HATA: Fazladan karakter ('{bh}') tespit edildi. Plaka tam olarak 7 karakter olmalıdır.")


def main():
    print("\n" + "*" * 70)
    print(
        "           Turing Makinesi Araç Plaka Formatı Tanıyıcı           "
    )
    print("*" * 70)
    print("Tanınacak Dil (Format): NNLLNNN (Örn: 55AB123)")
    print("  N -> Rakam (0-9)")
    print("  L -> Büyük Harf (A-Z)\n")

    plaka = input("Lütfen kontrol edilecek plaka bilgisini giriniz: ").strip()

    tm = PlakaTaniyiciTM(plaka)
    gecis_kurallarini_yukle(tm)
    tm.calistir()


if __name__ == "__main__":
    main()
