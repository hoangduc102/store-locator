# 🗺️ Store Locator - Frontend

Ứng dụng web tìm kiếm **trạm xăng** và **trạm sạc xe điện (EV)** gần bạn.

---

## 🎯 Vấn đề giải quyết

> *"Tôi đang lái xe và pin xe điện sắp hết / cần đổ xăng. Trạm nào gần nhất?"*

**Store Locator** giúp người dùng:
- 📍 Xem vị trí hiện tại trên bản đồ
- ⛽ Tìm trạm xăng gần nhất
- 🔌 Tìm trạm sạc xe điện gần nhất
- ➕ Đóng góp thêm địa điểm mới vào hệ thống

---

## 🖥️ Demo giao diện

```
┌─────────────────────────────────────────────────────────────────────┐
│  🗺️ Store Locator                                                   │
├─────────────────────────────────────────────┬───────────────────────┤
│                                             │  ➕ Thêm Location      │
│         🗺️ BẢN ĐỒ                           │  ┌─────────────────┐  │
│                                        [📍] │  │ Name:           │  │
│      ⛽ Trạm xăng A                          │  │ Type: [Gas/EV]  │  │
│              👤 Bạn ở đây                   │  │ Address:        │  │
│                    🔌 Trạm sạc B            │  │ Lat:    Long:   │  │
│         ⛽ Trạm xăng C                       │  │ [Add Location]  │  │
│                                             │  └─────────────────┘  │
│                                             │                       │
│                                             │  📋 Danh sách (3)     │
│                                             │  ├─ ⛽ Trạm xăng A 🗑️│
│                                             │  ├─ 🔌 Trạm sạc B  🗑️│
│                                             │  └─ ⛽ Trạm xăng C 🗑️│
└─────────────────────────────────────────────┴───────────────────────┘
```

---

## 📌 Chức năng chính

### 1. 🗺️ Bản đồ tương tác
- Hiển thị bản đồ OpenStreetMap
- **Tự động lấy vị trí hiện tại** của bạn khi mở app
- Nút **"Locate Me"** (góc phải trên) để định vị lại bất cứ lúc nào
- Marker màu xanh dương 👤: Vị trí của bạn

### 2. 📍 Xem các địa điểm trên bản đồ
- **Marker đỏ ⛽**: Trạm xăng (Gas Station)
- **Marker xanh lá 🔌**: Trạm sạc xe điện (EV Charging)
- Click vào marker để xem popup thông tin chi tiết (tên, loại, địa chỉ)

### 3. ➕ Thêm địa điểm mới
- Form đơn giản với các trường:
  - **Name**: Tên địa điểm
  - **Type**: Loại (Gas Station / EV Charging)
  - **Address**: Địa chỉ
  - **Latitude / Longitude**: Tọa độ
- Dữ liệu được lưu vào database qua API

### 4. 🗑️ Xóa địa điểm
- Danh sách địa điểm hiển thị bên phải màn hình
- Click nút xóa 🗑️ để xóa địa điểm khỏi database

---

## 🛠️ Tech Stack

| Công nghệ | Mục đích |
|-----------|----------|
| **Vue 3** | Frontend framework (Composition API) |
| **Vuetify 3** | Material Design UI components |
| **Leaflet** | Thư viện bản đồ (OpenStreetMap - miễn phí) |
| **Axios** | HTTP client gọi API backend |
| **Vite** | Build tool nhanh |

---

## 🚀 Cài đặt & Chạy locally

### Yêu cầu
- Node.js 18+ 
- npm hoặc yarn

### Các bước

```bash
# 1. Clone repo
git clone https://github.com/hoangduc102/store-locator-fe-web.git
cd store-locator-fe-web

# 2. Cài dependencies
npm install

# 3. Chạy dev server
npm run dev
```

App chạy tại: **http://localhost:3000**

### Build production

```bash
npm run build
```

Output nằm trong folder `dist/`

---

## ⚙️ Cấu hình API Backend

Mở file `src/api.js` và sửa `baseURL` thành URL backend của bạn:

```javascript
const api = axios.create({
  baseURL: "https://store-locator-be-production.up.railway.app",  // Thay đổi URL này
});
```

---

## 📁 Cấu trúc project

```
src/
├── App.vue                    # Component chính (layout)
├── api.js                     # Axios config gọi API
├── main.js                    # Entry point
├── components/
│   ├── MapView.vue            # 🗺️ Bản đồ Leaflet + nút định vị
│   ├── AddLocationForm.vue    # ➕ Form thêm địa điểm
│   └── LocationList.vue       # 📋 Danh sách + nút xóa
└── plugins/
    └── vuetify.js             # Cấu hình Vuetify theme
```

---

## 🌐 Deploy

### Vercel (khuyến nghị cho frontend)

1. Push code lên GitHub
2. Vào [vercel.com](https://vercel.com) → New Project → Import repo
3. Vercel tự động detect Vite
4. Click Deploy!

### Netlify

```bash
# Build command
npm run build

# Publish directory
dist
```

---

## 🔗 Liên kết

| | |
|---|---|
| **Backend repo** | [store-locator-be](https://github.com/hoangduc102/store-locator-be) |
| **Backend API docs** | https://your-backend.railway.app/docs |

---

## 👤 Tác giả

**Hoang Duc** - Intern/Fresher Portfolio Project

---

## 💡 Kỹ năng thể hiện qua dự án

| Kỹ năng | Chi tiết |
|---------|----------|
| **Vue 3 Composition API** | `ref`, `onMounted`, `watch`, component props/emits |
| **Vuetify 3** | v-card, v-btn, v-text-field, v-select, v-list, v-snackbar |
| **Leaflet Map** | Tạo bản đồ, custom markers, popup, layer groups |
| **Geolocation API** | `navigator.geolocation.getCurrentPosition()` |
| **Axios HTTP Client** | GET, POST, DELETE requests đến REST API |
| **Async/Await** | Xử lý bất đồng bộ khi gọi API |
| **Component Architecture** | Tách code thành các component tái sử dụng |

---

## 🔄 Flow hoạt động

```
┌──────────┐     GET /locations      ┌──────────┐     SELECT *        ┌────────────┐
│ Frontend │ ──────────────────────► │ Backend  │ ──────────────────► │ PostgreSQL │
│  (Vue)   │ ◄────────────────────── │ (FastAPI)│ ◄────────────────── │  Database  │
└──────────┘     JSON response       └──────────┘     rows data       └────────────┘
     │
     │ Hiển thị markers
     ▼
  🗺️ Bản đồ Leaflet
```

---

## 📝 License

MIT License
