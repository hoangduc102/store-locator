/**
 * API helper: tất cả các lời gọi đến backend đều qua đây.
 */

import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000", // FastAPI backend
});

export default {
  /** Lấy tất cả locations */
  getLocations() {
    return api.get("/locations");
  },

  /** Thêm location mới */
  createLocation(data) {
    return api.post("/locations", data);
  },

  /** Xóa location theo ID */
  deleteLocation(id) {
    return api.delete(`/locations/${id}`);
  },
};
