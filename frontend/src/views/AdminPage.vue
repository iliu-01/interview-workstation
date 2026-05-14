<template>
  <div class="admin-page">
    <AppHeader />
    <main class="admin-content">
      <div class="admin-topbar">
        <h2>用户管理</h2>
        <span class="user-count">共 {{ users.length }} 个用户</span>
      </div>

      <div v-if="loading" class="loading">加载中...</div>
      <div v-else-if="error" class="error-msg">
        {{ error }}
        <button class="btn" @click="fetchUsers">重试</button>
      </div>

      <div v-else class="user-table-wrap">
        <table class="user-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>用户名</th>
              <th>角色</th>
              <th>注册时间</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="u in users" :key="u.id">
              <td class="col-id">{{ u.id }}</td>
              <td class="col-username">{{ u.username }}</td>
              <td>
                <span class="role-badge" :class="u.role === 'admin' ? 'role-admin' : 'role-user'">
                  {{ u.role === "admin" ? "管理员" : "普通用户" }}
                </span>
              </td>
              <td class="col-date">{{ formatDate(u.created_at) }}</td>
              <td>
                <button
                  class="btn btn-delete-sm"
                  :disabled="u.id === authStore.user?.id"
                  @click="handleDelete(u)"
                >
                  删除
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";
import AppHeader from "../components/AppHeader.vue";
import api from "../api";

const router = useRouter();
const authStore = useAuthStore();

const users = ref([]);
const loading = ref(true);
const error = ref(null);

onMounted(() => {
  if (!authStore.isAdmin) {
    router.push("/board");
    return;
  }
  fetchUsers();
});

async function fetchUsers() {
  loading.value = true;
  error.value = null;
  try {
    const { data } = await api.get("/admin/users");
    users.value = data;
  } catch (err) {
    error.value = err.response?.data?.detail || "加载失败";
  } finally {
    loading.value = false;
  }
}

async function handleDelete(u) {
  if (!confirm(`确定删除用户「${u.username}」？该用户的所有投递数据也将被删除。`)) return;
  try {
    await api.delete(`/admin/users/${u.id}`);
    users.value = users.value.filter((x) => x.id !== u.id);
  } catch (err) {
    alert(err.response?.data?.detail || "删除失败");
  }
}

function formatDate(iso) {
  if (!iso) return "";
  return iso.replace("T", " ").slice(0, 19);
}
</script>

<style scoped>
.admin-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.admin-content {
  flex: 1;
  padding: 32px;
  max-width: 960px;
  width: 100%;
  margin: 0 auto;
}

.admin-topbar {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: 24px;
}

.admin-topbar h2 {
  font-size: 24px;
}

.user-count {
  color: var(--text-muted);
  font-size: 14px;
}

.loading {
  text-align: center;
  padding: 48px;
  color: var(--text-muted);
}

.error-msg {
  text-align: center;
  padding: 48px;
  color: var(--danger);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.user-table-wrap {
  overflow-x: auto;
}

.user-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}

.user-table th {
  text-align: left;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  color: var(--text-secondary);
  font-weight: 600;
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.user-table td {
  padding: 14px 16px;
  border-bottom: 1px solid var(--border);
  color: var(--text-primary);
}

.user-table tbody tr:hover {
  background: var(--bg-card-hover);
}

.col-id {
  color: var(--text-muted) !important;
  font-size: 12px;
  width: 48px;
}

.col-username {
  overflow-wrap: break-word;
}

.col-date {
  color: var(--text-secondary) !important;
  font-size: 12px;
}

.role-badge {
  display: inline-block;
  padding: 2px 10px;
  border-radius: 100px;
  font-size: 11px;
  font-weight: 600;
}

.role-admin {
  background: rgba(212, 160, 83, 0.2);
  color: var(--accent);
}

.role-user {
  background: rgba(160, 150, 138, 0.15);
  color: var(--text-secondary);
}

.btn-delete-sm {
  padding: 4px 14px;
  font-size: 12px;
  border: 1px solid var(--danger);
  color: var(--danger);
  background: transparent;
  border-radius: var(--radius);
  cursor: pointer;
  transition: all 0.15s;
}

.btn-delete-sm:hover {
  background: var(--danger);
  color: #fff;
}

.btn-delete-sm:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}
</style>
