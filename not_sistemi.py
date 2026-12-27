def ortalama_hesapla(vize, final):
    return vize * 0.4 + final * 0.6

def harf_notu_belirle(ort):
    if ort >= 85: return "AA"
    elif ort >= 70: return "BB"
    elif ort >= 50: return "CC"
    else: return "FF"

if __name__ == "__main__":
    ort = ortalama_hesapla(70, 80)
    print(f"Ortalama: {ort} | Harf Notu: {harf_notu_belirle(ort)}")