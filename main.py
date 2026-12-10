urunler = {
  {"Kahve",45,20},
  {"Sandvic",75,15},
  {"Su",10,50},
  {"Cikolata",30,4},
  }

for urun in urunler:
     print(urun[0], urun [1], urun [2],"adet")

ıf urun [2] <5:
      print("Kritik stok")
def satiş_yap():
ad = input("Ürün adı")
adet = int(input("satis miktarı":))
  for urun in urunler:
    ıf urun[0] == ad:
    if 0 adet <= urun[2]:
    urun[2]-= adet
    return adet *urun[1]
else:
  print("Gecersiz miktar veya yetersiz stok!")
    return 0
print("urun bulunamadı")
return 0
toplam_gelir=0
for i in range(3):
  toplam_gelir += satis_yap()
print("toplam gelir:", toplam_ gelir,"TL")

 def rapor_oluştur():
   wiht open ("rapor.txt","w", encoding="utf-8") as dosya:
   dosya.write ("market satıs raporu\n")

for urun in urunler:
  dosya.write(f"{urun[0]}: {urun[2]} adet kaldi\n")

dosya.write (f"toplam gelir: {toplam_gelir}TL")

print("rapor oluşturuldu.")
rapor_olustur()
