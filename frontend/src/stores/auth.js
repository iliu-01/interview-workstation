import { defineStore } from "pinia";
import api from "../api";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    user: JSON.parse(localStorage.getItem("user") || "null"),
    token: localStorage.getItem("token") || null,
    loading: false,
    error: null,
  }),

  getters: {
    isLoggedIn: (state) => !!state.token,
    isAdmin: (state) => state.user?.role === "admin",
  },

  actions: {
    async login(username, password) {
      this.loading = true;
      this.error = null;
      try {
        const { data } = await api.post("/auth/login", { username, password });
        this.token = data.token;
        this.user = data.user;
        localStorage.setItem("token", data.token);
        localStorage.setItem("user", JSON.stringify(data.user));
      } catch (err) {
        this.error = err.response?.data?.detail || "Login failed";
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async register(username, password) {
      this.loading = true;
      this.error = null;
      try {
        const { data } = await api.post("/auth/register", { username, password });
        this.token = data.token;
        this.user = data.user;
        localStorage.setItem("token", data.token);
        localStorage.setItem("user", JSON.stringify(data.user));
      } catch (err) {
        this.error = err.response?.data?.detail || "Registration failed";
        throw err;
      } finally {
        this.loading = false;
      }
    },

    logout() {
      this.token = null;
      this.user = null;
      localStorage.removeItem("token");
      localStorage.removeItem("user");
    },
  },
});
