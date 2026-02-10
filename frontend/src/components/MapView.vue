<template>
  <!-- Bản đồ OpenStreetMap hiển thị các marker -->
  <div style="position: relative; width: 100%; height: 100%">
    <div ref="mapContainer" style="width: 100%; height: 100%"></div>
    
    <!-- Nút lấy vị trí hiện tại -->
    <v-btn
      icon="mdi-crosshairs-gps"
      color="white"
      size="small"
      :loading="locating"
      style="position: absolute; top: 10px; right: 10px; z-index: 1000"
      @click="locateMe"
      title="Vị trí của tôi"
    />
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from "vue";
import L from "leaflet";

// Props nhận từ component cha
const props = defineProps({
  /** Danh sách locations để hiển thị marker */
  locations: {
    type: Array,
    default: () => [],
  },
});

const emit = defineEmits(["marker-click", "location-found"]);

const mapContainer = ref(null);
const locating = ref(false);
let map = null;
let markersLayer = null;
let userMarker = null;

// Icon cho trạm xăng (màu đỏ)
const gasIcon = L.divIcon({
  html: '<span class="mdi mdi-gas-station" style="font-size:28px;color:#D32F2F;text-shadow:1px 1px 2px rgba(0,0,0,0.5)"></span>',
  className: "custom-marker",
  iconSize: [28, 28],
  iconAnchor: [14, 28],
  popupAnchor: [0, -28],
});

// Icon cho trạm sạc EV (màu xanh lá)
const evIcon = L.divIcon({
  html: '<span class="mdi mdi-ev-station" style="font-size:28px;color:#388E3C;text-shadow:1px 1px 2px rgba(0,0,0,0.5)"></span>',
  className: "custom-marker",
  iconSize: [28, 28],
  iconAnchor: [14, 28],
  popupAnchor: [0, -28],
});

// Icon cho vị trí người dùng (màu xanh dương)
const userIcon = L.divIcon({
  html: '<span class="mdi mdi-account-circle" style="font-size:32px;color:#1976D2;text-shadow:1px 1px 2px rgba(0,0,0,0.5)"></span>',
  className: "custom-marker",
  iconSize: [32, 32],
  iconAnchor: [16, 16],
});

// Vị trí mặc định (TP.HCM) - chỉ dùng khi không lấy được vị trí người dùng
const DEFAULT_LOCATION = [10.762622, 106.66017];

/** Khởi tạo bản đồ với vị trí cho trước */
function initMap(lat, lng, zoom = 15) {
  map = L.map(mapContainer.value).setView([lat, lng], zoom);

  // Thêm tile layer từ OpenStreetMap (miễn phí, không cần API key)
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: "&copy; OpenStreetMap contributors",
  }).addTo(map);

  // Layer group để quản lý markers
  markersLayer = L.layerGroup().addTo(map);

  // Render markers nếu đã có dữ liệu
  updateMarkers();
}

/** Thêm marker vị trí người dùng */
function addUserMarker(lat, lng) {
  if (userMarker) {
    map.removeLayer(userMarker);
  }
  userMarker = L.marker([lat, lng], { icon: userIcon })
    .addTo(map)
    .bindPopup("📍 Vị trí của bạn")
    .openPopup();
}

/** Khởi tạo bản đồ khi component mount - ưu tiên vị trí hiện tại */
onMounted(() => {
  locating.value = true;

  // Thử lấy vị trí hiện tại trước khi khởi tạo bản đồ
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(
      (position) => {
        const { latitude, longitude } = position.coords;
        
        // Khởi tạo bản đồ với vị trí hiện tại của người dùng
        initMap(latitude, longitude, 15);
        addUserMarker(latitude, longitude);
        
        emit("location-found", { latitude, longitude });
        locating.value = false;
      },
      (error) => {
        console.warn("Không lấy được vị trí, dùng vị trí mặc định:", error.message);
        // Không lấy được vị trí → dùng vị trí mặc định TP.HCM
        initMap(DEFAULT_LOCATION[0], DEFAULT_LOCATION[1], 13);
        locating.value = false;
      },
      {
        enableHighAccuracy: true,
        timeout: 10000,
        maximumAge: 0,
      }
    );
  } else {
    // Trình duyệt không hỗ trợ → dùng vị trí mặc định
    initMap(DEFAULT_LOCATION[0], DEFAULT_LOCATION[1], 13);
    locating.value = false;
  }
});

/** Lấy vị trí hiện tại của người dùng (khi click nút) */
function locateMe() {
  if (!navigator.geolocation) {
    alert("Trình duyệt không hỗ trợ định vị!");
    return;
  }

  locating.value = true;
  
  navigator.geolocation.getCurrentPosition(
    (position) => {
      const { latitude, longitude } = position.coords;
      
      // Di chuyển bản đồ đến vị trí người dùng
      map.setView([latitude, longitude], 15);
      
      // Thêm/cập nhật marker vị trí người dùng
      addUserMarker(latitude, longitude);
      
      // Emit event để component cha biết
      emit("location-found", { latitude, longitude });
      
      locating.value = false;
    },
    (error) => {
      console.error("Geolocation error:", error);
      alert("Không thể lấy vị trí. Vui lòng cho phép truy cập vị trí trong trình duyệt.");
      locating.value = false;
    },
    {
      enableHighAccuracy: true,
      timeout: 10000,
      maximumAge: 0,
    }
  );
}

/** Cập nhật markers khi danh sách locations thay đổi */
watch(
  () => props.locations,
  () => updateMarkers(),
  { deep: true }
);

function updateMarkers() {
  if (!markersLayer) return;

  // Xóa markers cũ
  markersLayer.clearLayers();

  // Thêm marker cho mỗi location
  props.locations.forEach((loc) => {
    const icon = loc.type === "gas" ? gasIcon : evIcon;
    const marker = L.marker([loc.latitude, loc.longitude], { icon });

    // Popup hiển thị thông tin khi click vào marker
    marker.bindPopup(`
      <strong>${loc.name}</strong><br/>
      <em>${loc.type === "gas" ? "⛽ Gas Station" : "🔌 EV Charging"}</em><br/>
      ${loc.address}
    `);

    marker.on("click", () => emit("marker-click", loc));
    markersLayer.addLayer(marker);
  });
}
</script>

<style scoped>
/* Đảm bảo marker icon không bị ảnh hưởng bởi Vuetify */
:deep(.custom-marker) {
  background: none !important;
  border: none !important;
}
</style>
