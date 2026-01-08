import requests
from bs4 import BeautifulSoup
import rommenu
import urllib3
import re

# SSL güvenlik uyarılarını kapat
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def baglanti_kur(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=15, verify=False)
        if response.status_code == 200:
            return response.content
    except Exception as e:
        print(f"Bağlantı hatası: {e}")
    return None

def temizle(metin):
    """Metindeki fazla boşlukları siler."""
    if metin:
        return " ".join(metin.split())
    return "Belirtilmemiş"

def tarih_duzelt(metin):
    """Metin içindeki 20251231 gibi sayıları atar, sadece GG.AA.YYYY formatını alır."""
    bulunan = re.search(r'\d{2}\.\d{2}\.\d{4}', metin)
    if bulunan:
        return bulunan.group()
    return metin

def bby_duyurulari_getir():
    url = "https://bby.hacettepe.edu.tr/duyurular.php"
    print(f"\n--> Duyurular çekiliyor: {url} ...\n")
    
    html = baglanti_kur(url)
    if not html: return

    soup = BeautifulSoup(html, "html.parser")
    satirlar = soup.find_all("tr") 
    
    print("-" * 75)
    print(f"{'BBY BÖLÜMÜ - GÜNCEL DUYURULAR':^75}")
    print("-" * 75)
    
    sayac = 0
    for satir in satirlar:
        sutunlar = satir.find_all("td")
        
        if len(sutunlar) >= 2:
            try:
                baslik = temizle(sutunlar[1].get_text())
                
                # Tarihi alıp temizliyoruz
                ham_tarih = temizle(sutunlar[-1].get_text())
                tarih = tarih_duzelt(ham_tarih)
                
                if len(baslik) > 3:
                    sayac += 1
                    print(f"{sayac}. {baslik}")
                    print(f"   TARİH: {tarih}")
                    print("-" * 75)
            except IndexError:
                continue
    
    if sayac == 0: print("Listelenecek duyuru bulunamadı.")

def main():
    rommenu.MenuSistemi.karsilama("Hacettepe BBY Bilgi Sistemi")
    
    # Menüde artık sadece duyurular var
    menu_secenekleri = {
        "Duyuruları Listele": bby_duyurulari_getir
    }
    
    rommenu.MenuSistemi.menuyuCalistir(menu_secenekleri)

if __name__ == "__main__":
    main()