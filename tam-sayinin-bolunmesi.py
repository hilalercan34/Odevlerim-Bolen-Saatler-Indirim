sayi = int(input("Pozitif bir sayı giriniz: "))

if sayi < 0:
  for i in ranger(1, sayi + 1):
    if sayi % i == 0:
      print(i)
else:
  print("Pozitif bir sayı giriniz")
  
