print("🕵️ DEDektif Sorgu Oyunu")
print("Her şüpheliye aynı soruları sor ve en şüpheli kişiyi bul!\n")

# Şüpheliler
supheliler = ["Mert", "Zeynep", "Baran"]

# Sorular
sorular = [
    "Olay saatinde evde miydin? (evet/hayir): ",
    "Mağduru tanıyor musun? (evet/hayir): ",
    "O gece dışarı çıktın mı? (evet/hayir): "
]

# Tutarlı cevaplar (liste içinde liste)
dogru_cevaplar = [
    ["evet", "hayir", "hayir"],   # Mert
    ["hayir", "evet", "evet"],   # Zeynep
    ["evet", "evet", "hayir"]    # Baran
]

# Puanlar
puanlar = [0, 0, 0]

# Sorgu başlıyor
for i in range(len(supheliler)):
    print("\n🔍 Şüpheli:", supheliler[i])

    for j in range(len(sorular)):
        cevap = input(sorular[j]).strip().lower()

        if cevap == dogru_cevaplar[i][j]:
            puanlar[i] -= 1   # tutarlıysa
        else:
            puanlar[i] += 2   # tutarsızsa

# Puanları yazdır
print("\n📊 Şüphe Puanları:")
for i in range(len(supheliler)):
    print(supheliler[i], ":", puanlar[i])

# En şüpheliyi bul (max kullanmadan)
en_yuksek_puan = puanlar[0]
en_supheli_index = 0

for i in range(1, len(puanlar)):
    if puanlar[i] > en_yuksek_puan:
        en_yuksek_puan = puanlar[i]
        en_supheli_index = i

en_supheli = supheliler[en_supheli_index]

# Oyuncu tahmini
tahmin = input("\n🧠 Son kararın kim?: ").strip()

if tahmin == en_supheli:
    print("✅ Doğru tahmin, dosyayı kapattın!")
else:
    print("❌ Yanlış tahmin, tekrar düşün!")
