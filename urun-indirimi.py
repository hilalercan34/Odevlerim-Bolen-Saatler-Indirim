toplam = 0

fiyat = float(input("Ürün fiyatını giriniz: "))

while fiyat != 0:
  toplam = toplam + fiyat
  fiyat = float(input("Ürün fiyatını giriniz: ",))

  if toplam > 500:
    toplam = toplam -  (toplam * 0.10)
    print("%10 indirim uygulundı.")

print("Ödenecek tutar:", toplam, "TL")
