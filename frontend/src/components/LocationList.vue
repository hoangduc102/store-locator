<template>
  <!-- Danh sách tất cả locations -->
  <v-card elevation="2">
    <v-card-title class="text-h6">
      <v-icon class="mr-2">mdi-format-list-bulleted</v-icon>
      Locations ({{ locations.length }})
    </v-card-title>

    <!-- Hiển thị khi chưa có dữ liệu -->
    <v-card-text v-if="locations.length === 0">
      <p class="text-grey">No locations yet. Add one above!</p>
    </v-card-text>

    <!-- Danh sách các location -->
    <v-list v-else density="compact">
      <v-list-item
        v-for="loc in locations"
        :key="loc.id"
        class="py-2"
      >
        <!-- Icon theo loại -->
        <template #prepend>
          <v-icon :color="loc.type === 'gas' ? 'red' : 'green'">
            {{ loc.type === "gas" ? "mdi-gas-station" : "mdi-ev-station" }}
          </v-icon>
        </template>

        <!-- Thông tin location -->
        <v-list-item-title>{{ loc.name }}</v-list-item-title>
        <v-list-item-subtitle>
          {{ loc.address }}
        </v-list-item-subtitle>

        <!-- Nút xóa -->
        <template #append>
          <v-btn
            icon="mdi-delete"
            color="red"
            variant="text"
            size="small"
            @click="emit('delete', loc.id)"
          />
        </template>
      </v-list-item>
    </v-list>
  </v-card>
</template>

<script setup>
defineProps({
  /** Danh sách locations */
  locations: {
    type: Array,
    default: () => [],
  },
});

const emit = defineEmits(["delete"]);
</script>
