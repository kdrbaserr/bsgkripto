# Rastgele Şifreleme Projesi (Random Encryption Project)

Bu proje, Python kullanarak basit bir rastgele substitüsyon (yer değiştirme) şifreleme algoritması uygular. Bireysel proje ödevi için hazırlanmıştır.

## Özellikler

- **Rastgele Anahtar Oluşturma:** İngilizce alfabesi, rakamlar ve noktalama işaretlerini karıştırarak benzersiz bir şifreleme anahtarı oluşturur.
- **Şifreleme (Encrypt):** Metinleri oluşturulan anahtara göre şifreler.
- **Şifre Çözme (Decrypt):** Şifrelenmiş metinleri orijinal haline döndürür.
- **Anahtar Saklama:** Anahtar bilgisi `encryption_key.json` dosyasına kaydedilir, böylece program kapatılsa bile aynı anahtarla işlem yapılabilir.

## Kurulum ve Çalıştırma

1. Python'un yüklü olduğundan emin olun (Python 3.x önerilir).
2. Proje klasörüne gidin:
   ```bash
   cd random-encryption-project
   ```
3. Uygulamayı çalıştırın:
   ```bash
   python main.py
   ```

## Kullanım

Programı çalıştırdıktan sonra menüden seçim yapabilirsiniz:

1. **Yeni Anahtar Oluştur:** Şifreleme için yeni bir rastgele harita oluşturur.
2. **Metin Şifrele:** Girilen metni mevcut anahtar ile şifreler.
3. **Metin Çöz:** Şifreli metni orijinal haline çevirir.

## Örnek

**Orijinal:** Merhaba Dünya
**Şifreli:** x7K!9m $#vzP (Örnek)

---

Bu proje eğitim amaçlıdır. Profesyonel güvenlik gerektiren durumlarda standart şifreleme algoritmaları (AES, RSA vb.) kullanılmalıdır.
