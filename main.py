# 1-10
# 1
def son(a):
    if a > 0:
        return "Musbat!"
    else:
        return "Manifiy yoji nol"

x = -10
res = son(x)
print(res)

y = 27
res = sorted(y)
print(f'{y} soni {res}')

# 2
def juft_son(a):
    if a % 2 == 0:
        return True
    else:
        False

res = juft_son(6)
print(res)

# 3
def son(a):
    if a > 100:
        return "Katta!"
    else:
        return "Kichik!"

res = son(120)
print(res)

# 4
def sonlar(a, b):
    if a == b:
        return "Teng!"
    else:
        "Teng emas!"

res = sonlar(7, 7)
print(res)

# 5
def tenglik(yosh):
    if yosh >= 18:
        return "Ruxsat beriladi!"
    else:
        return "Ruxsat berilmaydi!"

res = tenglik(16)
print(res)

# 6
def son(a):
    if a == 0:
        return 'Nol'
    else:
        return "Nol emas"

res = son(1)
print(res)

# 7
def harf(a):
    if a.isupper():
        return "Katta harf!"
    elif a.islower():
        return "Kichik harf!"

res = harf("j")
print(res)

# 8
def parol(a):
    if len(a) < 8:
        return "Juda qisqa"
    else:
        return "qabul qilindi!"

res = parol("yoq")
print(res)

# 9
def matn(a):
    if a == " ":
        return "Bosh matn!"
    else:
        return "Matn mavjud!"

res = matn(" ")
print(res)

# 10
def oraliq(son):
    if son == 10 and 20:
        return "Oraliq"
    else:
        return "Oraliq emas"

res = oraliq(15)
print(res)



# 11-20
# 11
def ism_tenglik(ism):
    if ism == "Admin":
        return "Xush kelibsiz, Admin!"
    else:
        "Xush kelibsiz, Foydanalovchi!"

res = ism_tenglik("Admin")
print(res)

# 12
def salom_tekshir(matn):
    if matn.startswith("salom"):
        return "Salomlashuv bor"
    else:
        return "Salomlashuv yo‘q"

res = salom_tekshir("salom dostim")
print(res)

# 13
def oxiri_a(matn):
    if matn[-1] == "a":
        return True
    else:
        return False

res = oxiri_a("olma")
print(res)

# 14
def soz_katta(matn):
    if len(matn) > 5:
        return "Uzun soz"
    else:
        return "Qisqa soz"

res = soz_katta("Jamshid")
print(res)

# 15
def login_tekshir(login):
    if " " in login:
        return "Xato login"
    else:
        return "To‘g‘ri login"

res = "jamshid01"
print(res)
