```mermaid
graph TD
    A([Başlat]) --> B{Ana Menü}
    B -->|1| C[Yeni Anahtar Oluştur]
    B -->|2| D[Metin Şifrele]
    B -->|3| D2[Metin Çöz]
    B -->|4| E([Çıkış])

    %% 1. Yeni Anahtar Oluşturma Akışı
    C --> C1[Karakter Setini Al]
    C1 --> C2[Karakterleri Karıştır]
    C2 --> C3[Eşleşme Haritası Oluştur]
    C3 --> C4[encryption_key.json Dosyasına Kaydet]
    C4 --> F[Sonucu Ekrana Yaz]
    F --> B

    %% 2. Şifreleme Akışı
    D --> G{Anahtar Dosyası Var mı?}
    G -- Hayır --> H[Hata Mesajı Göster]
    H --> B
    G -- Evet --> I[JSON Dosyasından Anahtarı Yükle]
    I --> J[/Kullanıcıdan Metin Al/]
    J --> K[Her Karakteri Dönüştür]
    K --> L[/Şifreli Metni Göster/]
    L --> B

    %% 3. Deşifre Akışı
    D2 --> M{Anahtar Dosyası Var mı?}
    M -- Hayır --> H
    M -- Evet --> N[JSON Dosyasından Anahtarı Yükle]
    N --> O[/Şifreli Metni Al/]
    O --> P[Ters Harita ile Karakterleri Dönüştür]
    P --> R[/Çözülmüş Metni Göster/]
    R --> B
```
