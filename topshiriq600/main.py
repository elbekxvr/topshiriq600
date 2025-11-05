# # def sonlar_yigindisi(sonlar: list[int]) -> int:
# #     yigindi = 0
# #     for son in sonlar:
# #         yigindi += son
# #     return yigindi
# # sonlar = [1, 2, 3, 4, 5] 
# # natija = sonlar_yigindisi(sonlar)
# # print(natija) 

# # def matn_uzunligi(matn: str) -> int:
# #     return len(matn)
# # matn = "mars it schoolda eng zor ustoz azizbek aka"
# # natija = matn_uzunligi(matn)
# # print(natija)

# # def faktorial(son: int) -> int:
# #     natija = 1
# #     for i in range(1, son + 1):
# #         natija *= i
# #     return natija
# # son = 5
# # natija = faktorial(son)
# # print(natija)

# def finnobaci(son: int) -> int:
#     if son <= 0:
#         return 0
#     elif son == 1:
#         return 1
#     else:
#         return finnobaci(son - 1) + finnobaci(son - 2)
# son = 7
# natija = finnobaci(son)
# print(natija)

# def juft_sonlar(sonlar: list) -> list:
#     natija = []
#     for son in sonlar:
#         if son % 2 == 0:
#             natija.append(son)
#     return natija
# sonlar = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# natija = juft_sonlar(sonlar)
# print(natija)  

# def palindrommi(soz: str) -> bool:
    
#     soz = soz.lower()
#     return soz == soz[::-1]
# soz = "Radar"
# natija = palindrommi(soz)
# print(natija)

# def daraja(son: int, daraja: int) -> int:
#     return son ** daraja
# natija = daraja(2, 3)
# print(natija)  

# def ism_bosh_harf(ismlar: list) -> list:
#     tangi_ismlar = []
#     for ism in ismlar:
#         tangi_ismlar.append(ism.capitalize())
#     return tangi_ismlar
# ismlar = ["diyar", "azizbek", "abdujalil", "ozodbek"]
# natija = ism_bosh_harf(ismlar)
# print(natija) 

# def eng_katta_qiymat(lugat: dict[str, int]) -> int:
#     qiymatlar = list(lugat.values())
#     eng_katta = qiymatlar[0]
#     for qiymat in qiymatlar:
#         if qiymat > eng_katta:
#             eng_katta = qiymat

#     return eng_katta
# malumotlar = {"diyar": 75, "abdujalil": 90, "elbek": 82}
# print(eng_katta_qiymat(malumotlar))