<template>
  <div class="board-page">
    <AppHeader />
    <main class="board-content">
      <div v-if="store.loading" class="loading">加载中...</div>
      <div v-else-if="store.error" class="error-msg">
        {{ store.error }}
        <button class="btn" @click="store.fetchApplications()">重试</button>
      </div>
      <KanbanBoard
        v-else
        @add="openCreateModal"
        @cardClick="selected = $event"
      />
    </main>

    <CardFormModal
      v-if="showCreateModal"
      @close="showCreateModal = false"
      @saved="onSaved"
    />

    <CardDetailModal
      v-if="selected"
      :application="selected"
      @close="selected = null"
      @updated="onSaved"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useApplicationsStore } from "../stores/applications";
import AppHeader from "../components/AppHeader.vue";
import KanbanBoard from "../components/KanbanBoard.vue";
import CardFormModal from "../components/CardFormModal.vue";
import CardDetailModal from "../components/CardDetailModal.vue";

const store = useApplicationsStore();
const showCreateModal = ref(false);
const selected = ref(null);

onMounted(() => {
  store.fetchApplications();
});

function openCreateModal() {
  showCreateModal.value = true;
}

function onSaved() {
  store.fetchApplications();
}
</script>

<style scoped>
.board-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.board-content {
  flex: 1;
  padding: 24px 32px;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.loading {
  text-align: center;
  padding: 48px;
  color: var(--text-muted);
  overflow-wrap: break-word;
}

.error-msg {
  text-align: center;
  padding: 48px;
  color: var(--danger);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  overflow-wrap: break-word;
}
</style>
