# Online Medicine (MADICINE)

Flask web app for an online pharmacy: medicine search, cart & checkout, prescription upload/review,
allergy warnings, inventory and user management.

## Project structure

```
medicine-store/
├── run.py                      # entry point
├── requirements.txt
├── app/
│   ├── __init__.py             # create_app() + Blueprint registration
│   ├── config.py               # settings (SECRET_KEY, UPLOAD_FOLDER, DELIVERY_FEE)
│   ├── core/                   # shared infrastructure
│   │   ├── database.py         #   SQLite + schema + seed data   (Singleton pattern)
│   │   └── events.py           #   system events                 (Observer pattern)
│   ├── modules/                # implementation modules (one Blueprint each)
│   │   ├── main/               #   Home page
│   │   ├── auth/               #   Register, Login + 2FA, Staff login, Logout
│   │   ├── catalog/            #   Medicine search & details
│   │   ├── allergies/          #   Allergy profile + conflict check
│   │   ├── cart/               #   Cart + totals
│   │   ├── checkout/           #   Checkout & payment            (Strategy pattern)
│   │   ├── orders/             #   My orders + order monitor
│   │   ├── prescriptions/      #   Upload prescription + pharmacist review
│   │   ├── inventory/          #   Stock, prices, availability   (Pharmacist)
│   │   ├── admin/              #   Users & roles management      (Admin)
│   │   └── chatbot/            #   Symptom chatbot
│   ├── templates/<module>/     # HTML pages grouped per module
│   └── static/
│       ├── css/style.css
│       ├── js/meds.js
│       └── vendor/bootstrap/
├── uploads/                    # uploaded prescriptions (git-ignored)
└── instance/                   # SQLite DB, created on first run (git-ignored)
```

## Modules

| Module | Routes | Role |
|---|---|---|
| main | `/` | Everyone |
| auth | `/register` `/login` `/verify` `/staff-login` `/logout` | Everyone |
| catalog | `/search` `/medicine` | Customer |
| allergies | `/allergies` | Customer |
| cart | `/cart` `/cart/add/<id>` | Customer |
| checkout | `/checkout` `/result` | Customer |
| orders | `/orders` `/monitor` | Customer / Staff |
| prescriptions | `/prescription` `/review` | Customer / Pharmacist |
| inventory | `/inventory` `/availability` | Pharmacist |
| admin | `/users` `/roles` | Admin |
| chatbot | `/chatbot` | Everyone |

## Run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

Open http://127.0.0.1:5000

## Demo accounts

| Role | Email | Password |
|---|---|---|
| Admin | admin@pharmacy.com | Admin@123 |
| Pharmacist | pharmacist@example.com | Pharma@123 |
| Customer | customer@example.com | User@123 |

## Notes before going public

- Set `SECRET_KEY` as an environment variable in production.
- Staff pages (`/users`, `/roles`, `/inventory`, `/review`...) have no role check yet.
- The 2FA step accepts `123456` as a fallback code (demo only).
