# 🗺️ Store Locator

Ứng dụng web hiển thị vị trí **trạm xăng** và **trạm sạc EV** trên bản đồ.

**Tech stack:** FastAPI · PostgreSQL · SQLAlchemy · Vue 3 · Vuetify · Leaflet (OpenStreetMap)

---

## 🚀 Live Demo

| Service  | URL |
| -------- | --- |
| **Frontend** | https://store-locator-fe-web.vercel.app/ |
| **Backend API** | https://web-production-fae46.up.railway.app/ |
| **API Docs** | https://web-production-fae46.up.railway.app/docs |

---

## Cấu trúc dự án

```
store-locator/
├── backend/          # FastAPI + SQLAlchemy
│   ├── main.py       # API endpoints (CRUD)
│   ├── database.py   # Kết nối PostgreSQL
│   ├── models.py     # SQLAlchemy model
│   ├── schemas.py    # Pydantic schemas
│   ├── seed.py       # Dữ liệu mẫu (5 locations)
│   └── requirements.txt
└── frontend/         # Vue 3 + Vuetify + Leaflet
    ├── src/
    │   ├── App.vue
    │   ├── api.js
    │   └── components/
    │       ├── MapView.vue
    │       ├── AddLocationForm.vue
    │       └── LocationList.vue
    └── package.json
```

---

## 1. Cài đặt PostgreSQL

### Windows

1. Tải PostgreSQL từ: https://www.postgresql.org/download/windows/
2. Chạy installer, chọn mật khẩu cho user `postgres` (ví dụ: `postgres`)
3. Giữ port mặc định `5432`
4. Sau khi cài, mở **pgAdmin** hoặc **psql** và tạo database:

```sql
CREATE DATABASE store_locator;
```

### macOS

```bash
brew install postgresql@16
brew services start postgresql@16
createdb store_locator
```

### Ubuntu/Debian

```bash
sudo apt update
sudo apt install postgresql
sudo -u postgres psql -c "CREATE DATABASE store_locator;"
```

> **Lưu ý:** Nếu mật khẩu PostgreSQL của bạn khác `postgres`, hãy sửa biến `DATABASE_URL` trong file `backend/database.py`.

---

## 2. Chạy Backend

```bash
# Di chuyển vào folder backend
cd backend

# Tạo virtual environment (khuyến khích)
python -m venv venv

# Kích hoạt venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy seed data (thêm 5 locations mẫu)
python seed.py

# Chạy server
uvicorn main:app --reload
```

Backend sẽ chạy tại: http://localhost:8000

API docs (tự động): http://localhost:8000/docs

---

## 3. Chạy Frontend

```bash
# Di chuyển vào folder frontend
cd frontend

# Cài đặt dependencies
npm install

# Chạy dev server
npm run dev
```

Frontend sẽ chạy tại: http://localhost:3000

---

## 4. Sử dụng

1. Mở trình duyệt tại http://localhost:3000
2. Bản đồ sẽ hiển thị các marker (trạm xăng = đỏ, trạm sạc = xanh)
3. Dùng form bên phải để thêm location mới
4. Click nút 🗑️ để xóa location

---

## API Endpoints

| Method | URL                 | Mô tả                 |
| ------ | ------------------- | ----------------------- |
| GET    | `/locations`      | Lấy tất cả locations |
| GET    | `/locations/{id}` | Lấy 1 location         |
| POST   | `/locations`      | Thêm location mới     |
| DELETE | `/locations/{id}` | Xóa location           |

---

## Screenshots
