# LIFE MARKET

Django asosida yozilgan marketplace MVP loyihasi. Xaridorlar katalogdan mahsulot qidiradi, buyurtma beradi; sotuvchilar esa o‘z mahsulotlarini katalogga joylaydi.

## Texnologiyalar

- **Backend:** Python, Django 6.1 (CBV + FBV)
- **Database:** PostgreSQL (Neon serverless) — `DATABASE_URL` orqali; o‘rnatilmagan bo‘lsa `db.sqlite3` zaxira sifatida ishlaydi
- **Frontend:** Django Templates + Tailwind CSS (CDN)
- **Auth:** Django `AbstractUser` asosidagi `CustomUser` (Buyer / Seller rollari)
- **Sozlamalar:** `python-dotenv`, `dj-database-url`

## Rollar arxitekturasi

| Rol | Imkoniyatlar |
|---|---|
| **Buyer (Xaridor)** | Ro‘yxatdan o‘tish, mahsulotlarni qidirish/filtrlash, buyurtma berish, kabinetda o‘z buyurtmalarini ko‘rish |
| **Seller (Sotuvchi)** | Yuqoridagilarga qo‘shimcha: yangi mahsulot qo‘shish (rasm bilan), kabinetda o‘z mahsulotlarini boshqarish |
| **Admin** | Django admin panel orqali to‘liq boshqaruv |

## Sahifalar

- `/` — mahsulotlar katalogi (`?category=`, `?q=` filtrlar bilan)
- `/product/<id>/` — mahsulot tafsiloti + buyurtma berish formasi
- `/product/new/` — yangi mahsulot qo‘shish (faqat Seller)
- `/accounts/register/` — ro‘yxatdan o‘tish (rol tanlov bilan)
- `/accounts/login/` — kirish
- `/accounts/logout/` — chiqish
- `/accounts/dashboard/` — kabinet (rolga qarab buyurtmalar yoki mahsulotlar)
- `/admin/` — Django admin

## O‘rnatish va ishga tushirish

```bash
# 1. Virtual muhit yaratish va faollashtirish
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/macOS

# 2. Kutubxonalarni o‘rnatish
pip install -r requirements.txt

# 3. Muhit o‘zgaruvchilari
# .env faylini yarating:
#   DATABASE_URL=postgresql://user:pass@host/db?sslmode=require
#   SECRET_KEY=django-ish-kalit-bu-yerda
# (DATABASE_URL bo‘lmasa avtomatik sqlite3 ishlaydi)

# 4. Ma’lumotlar bazasini tayyorlash
python manage.py migrate

# 5. Superuser yaratish (admin panel uchun)
python manage.py createsuperuser

# 6. Ishga tushirish
python manage.py runserver
```

So‘ng http://127.0.0.1:8000/ manzilini oching.

## Render ga deploy qilish

1. [render.com](https://render.com) da **New → Web Service** → GitHub repo'ni ulang.
2. **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput`
3. **Start Command:** `gunicorn config.wsgi`
4. Environment Variables:

| O‘zgaruvchi | Qiymat |
|---|---|
| `SECRET_KEY` | `.env` dagi kalit (yoki yangi random) |
| `DATABASE_URL` | Neon PostgreSQL connection string |
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | `your-app.onrender.com` |
| `CSRF_TRUSTED_ORIGINS` | `https://your-app.onrender.com` |

5. Deploy'dan keyin `python manage.py migrate` ni Render Shell orqali bajaring (yoki `release` command sifatida qo'shing).

> **Eslatma:** `gunicorn` `requirements.txt` ga qo'shilmagan bo'lsa, `gunicorn==23.0.0` qo'shing yoki Start Command'da `daphne`/`waitress` ishlating.

## Loyiha tuzilishi

```
MY MARKET/
├── config/              # Django sozlamalari va asosiy URLlar
├── accounts/            # CustomUser, auth formalar, cabinet
├── LIFE_MARKET/         # Catalog, Category, Order modellari, views, shablonlar
├── media/               # Yuklangan mahsulot rasmlari
├── static/              # Statik fayllar
└── .env                 # DATABASE_URL (gitignore’da)
```
