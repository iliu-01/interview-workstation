<template>
  <header class="app-header">
    <div class="header-left">
      <h2 class="logo">工作台</h2>
      <nav class="header-nav">
        <RouterLink to="/board">看板</RouterLink>
        <RouterLink v-if="authStore.isAdmin" to="/admin" class="admin-link">管理</RouterLink>
      </nav>
    </div>
    <div class="header-right">
      <span class="user-name">{{ authStore.user?.username }}</span>
      <button class="btn" @click="handleLogout">退出</button>
    </div>
  </header>
</template>

<script setup>
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const router = useRouter();
const authStore = useAuthStore();

function handleLogout() {
  authStore.logout();
  router.push("/login");
}
</script>

<style scoped>
.app-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 32px;
  background: var(--bg-card);
  border-bottom: 1px solid var(--border);
}

.header-left {
  display: flex;
  align-items: center;
  gap: 32px;
}

.logo {
  font-size: 22px;
  color: var(--accent);
  overflow-wrap: break-word;
}

.header-nav {
  display: flex;
  gap: 12px;
}

.header-nav a {
  font-size: 14px;
  color: var(--text-secondary);
  padding: 4px 12px;
  border-radius: var(--radius);
  transition: color 0.15s, background 0.15s;
}

.header-nav a:hover {
  color: var(--text-primary);
  background: var(--bg-card-hover);
}

.header-nav a.router-link-active {
  color: var(--accent);
  background: var(--accent-glow);
}

.admin-link {
  font-weight: 600;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

.user-name {
  font-size: 14px;
  color: var(--text-secondary);
  overflow-wrap: break-word;
  max-width: 160px;
}
</style>
