<template>
  <div
    class="kanban-column"
    :class="{ 'drag-over': isOver }"
    @dragover.prevent="isOver = true"
    @dragleave="isOver = false"
    @drop.prevent="handleDrop"
  >
    <div class="column-header">
      <span class="column-title">{{ column.title }}</span>
      <span class="column-count">{{ apps.length }}</span>
    </div>
    <div class="column-body">
      <KanbanCard
        v-for="app in apps"
        :key="app.id"
        :application="app"
        @dragStart="$emit('dragStart', $event, app.id)"
        @click="$emit('cardClick', app)"
      />
      <div v-if="apps.length === 0" class="column-empty">暂无</div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import KanbanCard from "./KanbanCard.vue";

const props = defineProps({
  column: { type: Object, required: true },
  apps: { type: Array, required: true },
});

const emit = defineEmits(["dragStart", "drop", "cardClick"]);

const isOver = ref(false);

function handleDrop() {
  isOver.value = false;
  emit("drop", props.column.id);
}
</script>

<style scoped>
.kanban-column {
  flex: 1;
  min-width: 240px;
  max-width: 320px;
  background: var(--bg-column);
  border-radius: var(--radius);
  padding: 12px;
  display: flex;
  flex-direction: column;
  transition: background 0.2s;
}

.kanban-column.drag-over {
  background: var(--bg-card-hover);
  border-color: var(--accent);
  box-shadow: inset 0 0 0 1px var(--accent-glow);
}

.column-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
  padding: 0 4px;
}

.column-title {
  font-family: var(--font-display);
  font-size: 14px;
  color: var(--text-primary);
  overflow-wrap: break-word;
}

.column-count {
  font-size: 12px;
  color: var(--text-muted);
  background: var(--bg-card);
  padding: 2px 8px;
  border-radius: 10px;
}

.column-body {
  flex: 1;
  overflow-y: auto;
}

.column-empty {
  text-align: center;
  padding: 24px 0;
  font-size: 13px;
  color: var(--text-muted);
}
</style>
