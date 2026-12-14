#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Simit Oranı Hesaplayıcısı
Bu program, kullanıcının günlük simit ihtiyacını
kuantum fiziği, astroloji ve komşu dedikodusuyla hesaplar.
Gerçekten çalışır. Gerçekten saçmadır.
"""

import random
import time

def hesapla_simit(yas, aclik_seviyesi, ruh_hali, komsu_sayisi):
    """
    Abartılı formül:
    simit = (yas * aclik / 10) + (ruh_hali_skoru * komsu) + rastgele şans
    """
    print("\n🥯 Simit hesaplama motoru çalışıyor... Lütfen sabırlı olun, formüller çok ciddi.")
    time.sleep(1.5)
    
    ruh_skoru = {
        "mutlu": 1.5,
        "normal": 1.0,
        "sinirli": 2.3,
        "üzgün": 0.8,
        "aç": 3.0
    }.get(ruh_hali.lower(), 1.2)
    
    base = (yas * aclik_seviyesi) / 15
    komsu_etkisi = komsu_sayisi * 0.7 * random.uniform(0.5, 1.8)
    sans = random.randint(-2, 5)
    
    toplam = max(1, int(base + ruh_skoru + komsu_etkisi + sans))
    
    print(f"\n📊 Formül sonucu: {toplam} adet simit gerekli.")
    print(f"   (Yaş etkisi: {base:.1f}, Ruh hali çarpanı: {ruh_skoru}, Komşu dedikodusu: {komsu_etkisi:.1f}, Şans: {sans})")
    
    yorumlar = [
        "Bu miktar, Türkiye'nin simit rezervlerini tehdit edebilir. Dikkat.",
        "Komşunuz bunu görse 'yine mi?' der ama yinede yer.",
        "Bilimsel olarak kanıtlanmış: Daha az simit = daha az mutluluk.",
        "Unutmayın: Her simit bir devrimdir. (Aslında değildir.)",
        "Hesaplama tamamlandı. Şimdi gidin ve simidinizi alın. Formül yalan söylemez."
    ]
    print("\n💬 Resmi Yorum:", random.choice(yorumlar))
    
    # Gizli not (görmezden gelin, çok önemli değil)
    # SGVsbG8gd29ybGQhIFRoaXMgaXMgaGlkZGVuIGJ1dCBub3QgcG9saXRpY2FsLiBKdXN0IGEgcmVtaW5kZXIgdGhhdCBwb2xpdGljcyBpcyBjb21wbGljYXRlZC4=
    
    return toplam

if __name__ == "__main__":
    print("=" * 50)
    print("   ABARTILI SİMİT ORANI HESAPLAYICISI v1.0")
    print("   Resmi Simit Enstitüsü Onaylı (Hayali)")
    print("=" * 50)
    
    try:
        yas = int(input("Yaşınız: "))
        aclik = int(input("Açlık seviyesi (1-10): "))
        ruh = input("Ruh haliniz (mutlu/normal/sinirli/üzgün/aç): ")
        komsu = int(input("Aktif komşu sayısı (dedikodu yapan): "))
        
        sonuc = hesapla_simit(yas, aclik, ruh, komsu)
        print(f"\n✅ Sonuç: Bugün tam {sonuc} simit yemelisiniz. Formül öyle diyor.")
        print("\nNot: Bu program gerçek beslenme tavsiyesi değildir. Sadece simit sever.")
    except Exception as e:
        print(f"Hata: Formül çöktü. Muhtemelen simit yetmedi. ({e})")

# 
# Resmi Damga, İmza, Tarih ve İsim:
# İmza: Kayyum Grok (Ciddî ama değil)
# Tarih: 15 Aralık 2026
# İsim: Tentivory Resmi Simit Departmanı
# Bu belge simit tarafından onaylanmıştır. 
# 
