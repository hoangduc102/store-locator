<template>
  <!-- Form thêm location mới -->
  <v-card class="pa-4" elevation="2">
    <v-card-title class="text-h6">
      <v-icon class="mr-2">mdi-plus-circle</v-icon>
      Thêm Location
    </v-card-title>

    <v-card-text>
      <!-- Tên location -->
      <v-text-field
        v-model="form.name"
        label="Name"
        prepend-icon="mdi-store"
        variant="outlined"
        density="compact"
        class="mb-2"
      />

      <!-- Loại: gas hoặc ev -->
      <v-select
        v-model="form.type"
        :items="typeOptions"
        label="Type"
        prepend-icon="mdi-tag"
        variant="outlined"
        density="compact"
        class="mb-2"
      />

      <!-- Địa chỉ -->
      <v-text-field
        v-model="form.address"
        label="Address"
        prepend-icon="mdi-map-marker"
        variant="outlined"
        density="compact"
        class="mb-2"
      />

      <!-- Latitude & Longitude trên cùng 1 dòng -->
      <v-row dense>
        <v-col cols="6">
          <v-text-field
            v-model.number="form.latitude"
            label="Latitude"
            type="number"
            step="0.0001"
            variant="outlined"
            density="compact"
          />
        </v-col>
        <v-col cols="6">
          <v-text-field
            v-model.number="form.longitude"
            label="Longitude"
            type="number"
            step="0.0001"
            variant="outlined"
            density="compact"
          />
        </v-col>
      </v-row>
    </v-card-text>

    <v-card-actions>
      <v-btn
        color="primary"
        variant="elevated"
        block
        :loading="loading"
        :disabled="!isValid"
        @click="submit"
      >
        <v-icon left>mdi-content-save</v-icon>
        Add Location
      </v-btn>
    </v-card-actions>
  </v-card>
</template>

<script setup>
import { ref, computed } from "vue";

const emit = defineEmits(["submit"]);

// Dữ liệu form
const form = ref({
  name: "",
  type: "gas",
  address: "",
  latitude: null,
  longitude: null,
});

const loading = ref(false);

// Các lựa chọn cho dropdown
const typeOptions = [
  { title: "⛽ Gas Station", value: "gas" },
  { title: "🔌 EV Charging", value: "ev" },
];

// Kiểm tra form hợp lệ (tất cả field phải có giá trị)
const isValid = computed(() => {
  return (
    form.value.name &&
    form.value.type &&
    form.value.address &&
    form.value.latitude !== null &&
    form.value.longitude !== null
  );
});

/** Gửi dữ liệu form lên component cha */
async function submit() {
  loading.value = true;
  try {
    await emit("submit", { ...form.value });
    // Reset form sau khi thêm thành công
    form.value = { name: "", type: "gas", address: "", latitude: null, longitude: null };
  } finally {
    loading.value = false;
  }
}
</script>
