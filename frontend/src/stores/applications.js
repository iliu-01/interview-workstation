import { defineStore } from "pinia";
import api from "../api";

const COLUMNS = [
  { id: "wishlist", title: "待投递" },
  { id: "applied", title: "已投递" },
  { id: "interview", title: "面试中" },
  { id: "offer", title: "Offer" },
];

export const useApplicationsStore = defineStore("applications", {
  state: () => ({
    applications: [],
    columns: COLUMNS,
    loading: false,
    error: null,
  }),

  getters: {
    appsByStatus: (state) => (status) =>
      state.applications.filter((a) => a.status === status),
  },

  actions: {
    async fetchApplications() {
      this.loading = true;
      this.error = null;
      try {
        const { data } = await api.get("/applications");
        this.applications = data;
      } catch (err) {
        this.error = err.response?.data?.detail || "Failed to load";
      } finally {
        this.loading = false;
      }
    },

    async createApplication(form) {
      const tempId = Date.now();
      const temp = { ...form, id: tempId };
      this.applications.unshift(temp);
      try {
        const { data } = await api.post("/applications", form);
        const idx = this.applications.findIndex((a) => a.id === tempId);
        if (idx !== -1) this.applications[idx] = data;
      } catch {
        this.applications = this.applications.filter((a) => a.id !== tempId);
        throw new Error("创建失败");
      }
    },

    async updateApplication(id, form) {
      const idx = this.applications.findIndex((a) => a.id === id);
      const prev = idx !== -1 ? { ...this.applications[idx] } : null;
      if (idx !== -1) Object.assign(this.applications[idx], form);
      try {
        const { data } = await api.put(`/applications/${id}`, form);
        if (idx !== -1) this.applications[idx] = data;
      } catch {
        if (idx !== -1 && prev) this.applications[idx] = prev;
        throw new Error("更新失败");
      }
    },

    async deleteApplication(id) {
      const idx = this.applications.findIndex((a) => a.id === id);
      const removed = idx !== -1 ? this.applications.splice(idx, 1)[0] : null;
      try {
        await api.delete(`/applications/${id}`);
      } catch {
        if (removed) this.applications.splice(idx, 0, removed);
        throw new Error("删除失败");
      }
    },

    async moveApplication(id, newStatus) {
      const app = this.applications.find((a) => a.id === id);
      if (!app) return;
      const prevStatus = app.status;
      app.status = newStatus;
      try {
        await api.put(`/applications/${id}`, { status: newStatus });
      } catch {
        app.status = prevStatus;
        throw new Error("移动失败");
      }
    },
  },
});
