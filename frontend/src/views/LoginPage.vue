<template>
  <div class="login-page">
    <div class="login-card">
      <h1 class="login-title">面试工作台</h1>
      <p class="login-subtitle">追踪每一次投递，管理面试流程</p>

      <form @submit.prevent="handleSubmit" class="login-form">
        <label class="field">
          <span>用户名</span>
          <input v-model="username" type="text" placeholder="输入用户名" required autocomplete="username" />
        </label>
        <label class="field">
          <span>密码</span>
          <input v-model="password" type="password" placeholder="输入密码" required autocomplete="current-password" />
        </label>

        <p v-if="authStore.error" class="error-msg">{{ authStore.error }}</p>

        <div class="form-actions">
          <button type="submit" class="btn btn-primary" :disabled="authStore.loading">
            {{ isRegister ? "注册" : "登录" }}
          </button>
        </div>

        <p class="switch-mode">
          {{ isRegister ? "已有账号？" : "还没有账号？" }}
          <a href="#" @click.prevent="isRegister = !isRegister; authStore.error = null">
            {{ isRegister ? "去登录" : "去注册" }}
          </a>
        </p>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const router = useRouter();
const authStore = useAuthStore();

const username = ref("");
const password = ref("");
const isRegister = ref(false);

async function handleSubmit() {
  try {
    if (isRegister.value) {
      await authStore.register(username.value, password.value);
    } else {
      await authStore.login(username.value, password.value);
    }
    router.push("/board");
  } catch {
    // error handled in store
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.login-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 48px 40px;
  width: 400px;
  max-width: 100%;
  box-shadow: var(--shadow-md);
}

.login-title {
  font-size: 32px;
  margin-bottom: 4px;
  overflow-wrap: break-word;
}

.login-subtitle {
  color: var(--text-secondary);
  font-size: 14px;
  margin-bottom: 32px;
  overflow-wrap: break-word;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 13px;
  color: var(--text-secondary);
}

.field input {
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  background: var(--bg-page);
  font-size: 15px;
  color: var(--text-primary);
  outline: none;
  transition: border-color 0.2s;
}

.field input:focus {
  border-color: var(--accent);
}

.error-msg {
  color: var(--danger);
  font-size: 13px;
  overflow-wrap: break-word;
}

.form-actions {
  display: flex;
  gap: 12px;
  padding-top: 4px;
}

.form-actions .btn {
  flex: 1;
  padding: 12px;
  font-size: 15px;
}

.switch-mode {
  text-align: center;
  font-size: 13px;
  color: var(--text-secondary);
  overflow-wrap: break-word;
}
</style>
