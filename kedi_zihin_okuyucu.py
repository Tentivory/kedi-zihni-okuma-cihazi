#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kedi Zihni Okuma Cihazı
Kedilerin gizli düşüncelerini 'okuyan' absürt bir simülasyon.
Çalışır. Gerçekten. Ama sadece komik şeyler üretir.
"""

import random
import time
import sys

KEDI_DUSUNCELERI = [
    "Şu an uyusam mı yoksa 3 saat daha mı bakayım duvara?",
    "İnsan yine mi yemek verdi? Ben kralım aslında.",
    "Kutu... KUTU VAR! İçine girmeliyim. Hemen.",
    "Ayak... hareket ediyor. Av mı? Yoksa sadece ayak mı?",
    "Tuvaletim temizlenmeli. Hemen. Yoksa isyan çıkarırım.",
    "Bu insan neden sürekli beni okumaya çalışıyor? Gülünç.",
    "Miyav = 'Seni seviyorum' değil. Miyav = 'Yemek ver yoksa parçalarım.'",
    "Pencere kenarı benim tahtım. Kimse dokunmasın.",
    "Lazer pointer? Düşman! Yok etmeliyim!",
    "Uyku... sonsuz uyku... ama önce bir tur daha gezeceğim.",
    "Kuş sesi... dışarıda özgürlük var. Ama içerisi daha sıcak.",
    "Bu klavye tuşları... basmalı mıyım? Evet. Hepsi birden.",
]

def animasyon(metin, bekle=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(bekle)
    print()

def kedi_zihin_oku():
    print("=" * 50)
    animasyon("🐱 Kedi Zihni Okuma Cihazı başlatılıyor...")
    time.sleep(1)
    animasyon("Kuantum sensörler kalibre ediliyor...")
    time.sleep(0.8)
    animasyon("Miyav frekansları taranıyor...")
    time.sleep(0.8)
    animasyon("Bağlantı kuruldu! (Yalan)")
    print("=" * 50)
    print()

    for i in range(5):
        print(f"\n📡 Okuma #{i+1}:")
        time.sleep(0.5)
        dusunce = random.choice(KEDI_DUSUNCELERI)
        animasyon(f"   💭 {dusunce}", 0.02)
        time.sleep(1)

    print("\n" + "=" * 50)
    animasyon("Okuma tamamlandı. Kediler hâlâ sırlarını saklıyor.")
    print("Not: Bu cihaz hiçbir şeyi gerçekten okumaz. Sadece eğlence amaçlıdır.")
    print("=" * 50)

if __name__ == "__main__":
    try:
        kedi_zihin_oku()
    except KeyboardInterrupt:
        print("\n\nKediler bağlantıyı kesti. Kaçış başarılı.")
