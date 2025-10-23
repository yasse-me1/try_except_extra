#1. Foydalanuvchidan ikkita son kiritishni so‘rang. Agar kiritilgan qiymat son bo‘lmasa, ValueErrorni ushlab, foydalanuvchiga “Faqat son kiriting!” degan xabar chiqaring. Agar ikkala son ham to‘g‘ri bo‘lsa, ularning yig‘indisini chiqarish.
try:
    son = int(input("a sonni kiriting: "))
    son1 = int(input("b sonni kiriting: "))
except ValueError:
    print("Faqat son kiriting!")
else:
    print(son + son1)
#2. try-except yordamida foydalanuvchidan yoshini so‘rang. Agar u manfiy son kiritsa, “Yosh manfiy bo‘lishi mumkin emas!” deb chiqaring. Agar u matn kiritsa, “Iltimos, son kiriting!” deb chiqaring.
try:
    age = int(input("Please enter your age: "))
    if age < 0:
        print("Yosh manfiy bo'lishi mumkin emas!")
    else:
        print(age)
except ValueError:
    print("Iltimos, son kiriting!")
#3. Foydalanuvchi kiritgan fayl nomi bo‘yicha faylni o‘qishga harakat qiling. Agar fayl mavjud bo‘lmasa, yangi fayl yaratib, ichiga “Yangi fayl yaratildi” matnini yozing.
try:
    file_nom = input("Fayl nomini kiriting: ")
    with open(file_nom , "r") as file:
        print(file.read())
except FileNotFoundError:
    with open(file_nom , "w") as file:
        file.write("Bu yangi fayl")
    print("Siz kiritgan fayl topilmadi! yangi yaratildi!")
#4. Foydalanuvchidan 3 ta son so‘rang va ularni ro‘yxatga (list) joylashtiring. Agar kiritilgan qiymatlardan biri noto‘g‘ri (masalan, matn) bo‘lsa, ValueErrorni ushlab, xabar chiqaring va dasturni davom ettiring.
list1 = []
while len(list1) < 3:
    try:
        son = int(input(f"{len(list1)+1}-sonni kiriting: "))
        list1.append(son)
    except ValueError:
        print("Qiymat xato kiritilgan! Iltimos, faqat son kiriting.")
#5. Quyidagi kodda qanday xatolik chiqishini toping va uni try-except orqali tuzating:
try:
    sonlar = [10, 20, 30]
    print(sonlar['1'])
except IndexError:
    print("Index hato!")
#6. Ikki sonni kiritib, ularning bo‘linmasini hisoblang. Agar ZeroDivisionError bo‘lsa — “0 ga bo‘lish mumkin emas”, agar ValueError bo‘lsa — “Faqat raqam kiriting”, aks holda “Hisob muvaffaqiyatli bajarildi” deb chiqaring.
try:
    a = int(input("a sonni kirit: "))
    b = int(input("b sonni kirit: "))
    natija = a // b
except ZeroDivisionError:
    print("0 ga bo'lish mumkin emas")
except ValueError:
    print("Qiymat xato kiritilgan!")
finally:
    print("Hisob muvoffaqiyatli bajarildi!")
#7. try-except-else-finally dan to‘liq foydalanib, foydalanuvchidan son kiriting: Agar son 0 dan kichik bo‘lsa — ValueError chiqaring. Agar son to‘g‘ri bo‘lsa — “Son qabul qilindi”. finally ichida — “Dastur tugadi” deb chiqaring.
try:
    son1 = int(input("Son kiriting: "))
except ValueError:
    print("Iltimos, faqat son kiriting!")
else:
    if son1 < 0:
        print("Son 0 dan kichik bo'lishi mumkin emas!")
    else:
        print("Son qabul qilindi!")
finally:
    print("Dastur tugadi!")
#8. dictionary ichidan kalit (key) bo‘yicha qiymat oling. Agar kiritilgan kalit mavjud bo‘lmasa, KeyErrorni ushlab, “Bunday kalit topilmadi” deb chiqaring. 
try:
    mahsulotlar = {'olma': 5000, 'banan': 8000, 'gilos': 12000}
    print(mahsulotlar["banan"])
except KeyError:
    print("Kalit xato!")
#9. Foydalanuvchidan butun son kiriting va uni sqrt() funksiyasi yordamida ildizini toping. Agar foydalanuvchi manfiy son kiritsa — “Manfiy sondan ildiz olish mumkin emas!” deb chiqaring.
import math

try:
    son = int(input("Butun son kiriting: "))
    if son < 0:
        print("Manfiy sondan ildiz olish mumkin emas!")
    else:
        ildiz = math.sqrt(son)
        print(ildiz)
except ValueError:
    print("Iltimos, faqat butun son kiriting!")
#10. Foydalanuvchidan matn kiriting va uni son (int)ga o‘tkazishga harakat qiling. Agar xatolik yuz bersa, “Bu matnni raqamga o‘tkazib bo‘lmaydi!” deb chiqaring. Ammo xatolik bo‘lmasa, sonni 2 barobar oshirib chiqarish.










