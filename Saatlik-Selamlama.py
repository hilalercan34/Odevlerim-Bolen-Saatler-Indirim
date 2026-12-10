saat = int(input("Saati giriniz (0-23): "))

if saat < 0 or saat > 23:
  print("Geçersiz saat")
elif saat < 12:
  print("Günaydın")
elif saat < 18:
  print("İyi günler")
else:
  print("İyi akşamlar")
  
