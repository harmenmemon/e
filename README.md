# 🛍️ FlaskShop — Production-Ready Flask eCommerce

A complete eCommerce web application built with **Python Flask**, **SQLAlchemy**, **Flask-Login**, and **Bootstrap 5**.

---

## ✨ Features

| Feature | Details |
|---|---|
| Auth | Register, login, logout with hashed passwords |
| Roles | Customer & Admin with separate access |
| Products | Listing, search, filter by category, detail page |
| Cart | Add, update quantity, remove items (persistent per user) |
| Checkout | Shipping + simulated payment, order snapshot |
| Orders | Full order history with status tracking |
| Admin | Dashboard, product CRUD, order status, user list |
| UI | Responsive Bootstrap 5, dark navy + gold theme |

---

## 🗂️ Project Structure

```
flask_shop/
├── run.py                   # Entry point
├── requirements.txt
└── app/
    ├── __init__.py          # App factory + seeding
    ├── models.py            # SQLAlchemy models
    ├── forms.py             # WTForms form classes
    ├── routes/
    │   ├── auth.py          # Register / Login / Logout
    │   ├── shop.py          # Product listing, detail, orders
    │   ├── cart.py          # Cart & checkout
    │   └── admin.py         # Admin panel
    ├── static/
    │   ├── css/style.css
    │   ├── js/main.js
    │   └── images/          # Product images go here
    └── templates/
        ├── base.html
        ├── auth/            # login.html, register.html
        ├── shop/            # index, product, cart, checkout, orders
        └── admin/           # dashboard, products, orders, users
```

---

## 🚀 Quick Start

### 1. Clone / download the project

```bash
cd flask_shop
```

### 2. Create and activate a virtual environment

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python run.py
```

Visit **http://localhost:5000** in your browser.

The database (`instance/shop.db`) is created automatically with 8 demo products on first run.

---

## 🔐 Demo Credentials

| Role | Email | Password |
|---|---|---|
| Admin | admin@shop.com | admin123 |
| Customer | Register a new account | — |

---

## 🖼️ Adding Real Product Images

Place `.jpg` / `.png` files in `app/static/images/`.

The demo products expect these filenames:
`headphones.jpg`, `keyboard.jpg`, `shoes.jpg`, `wallet.jpg`,
`watch.jpg`, `coffee.jpg`, `yoga.jpg`, `sunglasses.jpg`

If a file is missing, a placeholder image is shown automatically.

You can also upload images directly through the Admin panel when adding/editing products.

---

## 🗄️ Database Models

```
User        ── id, username, email, password (hashed), role, joined
Product     ── id, name, description, price, image, category, stock
Cart        ── id, user_id  (one-to-one with User)
CartItem    ── id, cart_id, product_id, quantity
Order       ── id, user_id, total_price, status, shipping fields
OrderItem   ── id, order_id, product_id, quantity, price_each (snapshot)
```

---

## 🔧 Configuration

| Setting | Default | Description |
|---|---|---|
| `SECRET_KEY` | `dev-secret-change-in-prod` | Set via env var in production |
| `SQLALCHEMY_DATABASE_URI` | `sqlite:///shop.db` | Change to PostgreSQL for production |
| `DEBUG` | `1` | Set `DEBUG=0` to disable |

---

## 🌐 Production Tips

1. **Change `SECRET_KEY`** — set it as an environment variable, never hardcode
2. **Use PostgreSQL** — swap the `SQLALCHEMY_DATABASE_URI` in `__init__.py`
3. **Use gunicorn** — `gunicorn "app:create_app()" --bind 0.0.0.0:8000`
4. **Serve static files** via nginx in production
5. **Set `DEBUG=0`** — never run with debug mode on in production

---

## 📦 Requirements

```
Flask==3.0.3
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Flask-WTF==1.2.1
WTForms==3.1.2
Werkzeug==3.0.3
email-validator==2.2.0
Pillow==10.4.0
```
