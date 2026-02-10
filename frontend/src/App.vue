<template>
  <v-app>
    <!-- Thanh header -->
    <v-app-bar color="primary" density="compact">
      <v-app-bar-title>
        <v-icon class="mr-2">mdi-map-marker-multiple</v-icon>
        Store Locator
      </v-app-bar-title>
    </v-app-bar>

    <v-main>
      <v-container fluid class="pa-4">
        <v-row>
          <!-- Cột trái: Bản đồ -->
          <v-col cols="12" md="8">
            <v-card elevation="2" style="height: 500px; overflow: hidden">
              <MapView :locations="locations" />
            </v-card>
          </v-col>

          <!-- Cột phải: Form + Danh sách -->
          <v-col cols="12" md="4">
            <!-- Form thêm location -->
            <AddLocationForm class="mb-4" @submit="addLocation" />

            <!-- Danh sách locations -->
            <LocationList
              :locations="locations"
              @delete="deleteLocation"
            />
          </v-col>
        </v-row>
      </v-container>

      <!-- Thông báo snackbar -->
      <v-snackbar v-model="snackbar.show" :color="snackbar.color" timeout="3000">
        {{ snackbar.text }}
      </v-snackbar>
    </v-main>
  </v-app>
</template>

<script setup>
import { ref, onMounted } from "vue";
import api from "./api";
import MapView from "./components/MapView.vue";
import AddLocationForm from "./components/AddLocationForm.vue";
import LocationList from "./components/LocationList.vue";

// Danh sách locations
const locations = ref([]);

// Snackbar thông báo
const snackbar = ref({ show: false, text: "", color: "success" });

function showMessage(text, color = "success") {
  snackbar.value = { show: true, text, color };
}

/** Tải tất cả locations từ backend */
async function loadLocations() {
  try {
    const res = await api.getLocations();
    locations.value = res.data;
  } catch (err) {
    showMessage("Failed to load locations", "error");
    console.error(err);
  }
}

/** Thêm location mới */
async function addLocation(data) {
  try {
    await api.createLocation(data);
    showMessage("Location added!");
    await loadLocations(); // Reload danh sách
  } catch (err) {
    showMessage("Failed to add location", "error");
    console.error(err);
  }
}

/** Xóa location */
async function deleteLocation(id) {
  try {
    await api.deleteLocation(id);
    showMessage("Location deleted!");
    await loadLocations(); // Reload danh sách
  } catch (err) {
    showMessage("Failed to delete location", "error");
    console.error(err);
  }
}

// Tải dữ liệu khi app khởi động
onMounted(() => {
  loadLocations();
});
</script>
