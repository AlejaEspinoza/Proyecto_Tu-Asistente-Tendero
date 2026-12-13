
import axios from "axios";

const api = axios.create({
  baseURL: "https://proyectotu-asistente-tendero-production.up.railway.app",
  headers: {
    "Content-Type": "application/json",
  },
});

export default api;

