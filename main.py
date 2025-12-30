import random
import string
import json
import os

KEYWORDS_FILE = 'encryption_key.json'

def generate_key():
    """Generates a random substitution key for all printable ASCII characters."""
    chars = string.printable.strip() # newline, carriage return vs strip edelim
    # string.printable includes whitespace, let's keep it simple: letters, digits, punctuation
    chars = string.ascii_letters + string.digits + string.punctuation + " "
    
    char_list = list(chars)
    shuffled_list = list(chars)
    random.shuffle(shuffled_list)
    
    key = {
        'chars': chars,
        'map': dict(zip(char_list, shuffled_list)),
        'reverse_map': dict(zip(shuffled_list, char_list))
    }
    
    with open(KEYWORDS_FILE, 'w', encoding='utf-8') as f:
        json.dump(key, f, indent=4)
        
    print(f"\n[+] Yeni rastgele anahtar oluşturuldu ve '{KEYWORDS_FILE}' dosyasına kaydedildi.")
    print(f"[+] Alfabe boyutu: {len(chars)}")

def load_key():
    if not os.path.exists(KEYWORDS_FILE):
        print(f"\n[!] HATA: Anahtar dosyası bulunamadı. Önce yeni bir anahtar oluşturun.")
        return None
        
    with open(KEYWORDS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def encrypt(message, key_data):
    cipher_map = key_data['map']
    encrypted_chars = []
    
    for char in message:
        # Eğer karakter haritamızda varsa şifrele, yoksa olduğu gibi bırak
        if char in cipher_map:
            encrypted_chars.append(cipher_map[char])
        else:
            encrypted_chars.append(char)
            
    return "".join(encrypted_chars)

def decrypt(ciphertext, key_data):
    reverse_map = key_data['reverse_map']
    decrypted_chars = []
    
    for char in ciphertext:
        if char in reverse_map:
            decrypted_chars.append(reverse_map[char])
        else:
            decrypted_chars.append(char)
            
    return "".join(decrypted_chars)

def main():
    while True:
        print("\n--- Rastgele Şifreleme Aracı ---")
        print("1. Yeni Anahtar Oluştur (Eski anahtar silinir!)")
        print("2. Metin Şifrele")
        print("3. Metin Çöz (Deşifre Et)")
        print("4. Çıkış")
        
        choice = input("Seçiminiz: ")
        
        if choice == '1':
            generate_key()
            
        elif choice == '2':
            key_data = load_key()
            if key_data:
                msg = input("Şifrelenecek metni girin: ")
                enc = encrypt(msg, key_data)
                print(f"\n----------\nŞifreli Metin:\n{enc}\n----------")
                
        elif choice == '3':
            key_data = load_key()
            if key_data:
                msg = input("Çözülecek şifreli metni girin: ")
                dec = decrypt(msg, key_data)
                print(f"\n----------\nÇözülmüş Metin:\n{dec}\n----------")
                
        elif choice == '4':
            print("Görüşürüz!")
            break
        else:
            print("Geçersiz seçim.")

if __name__ == "__main__":
    main()
