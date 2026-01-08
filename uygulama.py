import requests
from bs4 import BeautifulSoup
import rommenu 

def etkinlikleri_listele():
    print("\n--- Hacettepe Etkinlikleri İndiriliyor... ---")
    url = "https://etkinlikler.hacettepe.edu.tr/"

    kimlik = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    
    try:
        cevap = requests.get(url, headers=kimlik)
        soup = BeautifulSoup(cevap.content, "html.parser")
        
        # Etkinlik başlıkları genelde h3, h4 veya a (link) içinde olur.
        # Hepsini tarıyoruz (Geniş Arama)
        bulunanlar = soup.find_all(["h3", "h4", "a", "div", "p"])
        
        print("\n=== GÜNCEL ETKİNLİKLER ===")
        sayac = 0
        yazdirilanlar = []

        for eleman in bulunanlar:
            yazi = eleman.text.strip()

            if len(yazi) > 30 and yazi not in yazdirilanlar:
                
                print(f"* {yazi}")
                yazdirilanlar.append(yazi)
                sayac += 1
 
            if sayac >= 10:
                break
                
        if sayac == 0:
            print("Uygun uzunlukta etkinlik başlığı bulunamadı.")
            
    except Exception as hata:
        print(f"Hata oluştu: {hata}")

def haberleri_listele():
    print("\n--- Hacettepe Haberleri Getiriliyor ---")
    url = "https://gazete.hacettepe.edu.tr/"
    
    kimlik = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    
    try:
        cevap = requests.get(url, headers=kimlik) # Kimliğimizi göstererek giriyoruz
        soup = BeautifulSoup(cevap.content, "html.parser")
        
        bulunanlar = soup.find_all(["h3", "h4", "a", "div"])
        
        print("\n=== GÜNCEL HABERLER ===")
        sayac = 0
        yazdirilanlar = [] # Aynı haberi tekrar yazdırmamak için liste tutuyoruz

        for eleman in bulunanlar:
            yazi = eleman.text.strip()

            if len(yazi) > 15 and yazi not in yazdirilanlar:
                print(f"> {yazi}")
                yazdirilanlar.append(yazi)
                sayac += 1

            if sayac >= 10:
                break
        
        if sayac == 0:
            print("Haber başlıkları çekilemedi (Site yapısı farklı olabilir).")
            
    except Exception as hata:
        print(f"Haberlere ulaşılamadı: {hata}")


if __name__ == "__main__":
    rommenu.MenuSistemi.karsilama("HACETTEPE BİLGİ SİSTEMİ")

    menum = {
        "Etkinlikleri Listele": etkinlikleri_listele,
        "Haberleri Listele": haberleri_listele
    }

    rommenu.MenuSistemi.menuyuCalistir(menum)