def ortalama_hesapla(vize, final):
    return vize * 0.4 + final * 0.6

if __name__ == "__main__":
    ort = ortalama_hesapla(70, 80)
    print(f"Ortalama: {ort}")