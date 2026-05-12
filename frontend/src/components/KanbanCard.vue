<template>
  <div
    class="kanban-card"
    draggable="true"
    @dragstart="$emit('dragStart', $event, application.id)"
    @click="$emit('click', application)"
  >
    <div class="card-company">{{ application.company }}</div>
    <div class="card-position">{{ application.position }}</div>
    <div v-if="application.salary" class="card-meta card-salary">{{ application.salary }}</div>
    <div v-if="application.url" class="card-meta card-url">
      <svg class="link-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
      <span>{{ application.url }}</span>
    </div>
    <div v-if="application.notes" class="card-meta card-notes">{{ application.notes }}</div>
  </div>
</template>

<script setup>
defineProps({
  application: { type: Object, required: true },
});

defineEmits(["dragStart", "click"]);
</script>

<style scoped>
.kanban-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 12px;
  margin-bottom: 8px;
  cursor: grab;
  box-shadow: var(--shadow-sm);
  transition: box-shadow 0.15s, transform 0.15s;
  overflow: hidden;
}

.kanban-card:hover {
  box-shadow: var(--shadow-md);
  transform: translateY(-1px);
}

.kanban-card:active {
  cursor: grabbing;
}

.card-company {
  font-family: var(--font-display);
  font-size: 15px;
  font-weight: 500;
  color: var(--text-primary);
  margin-bottom: 2px;
  overflow-wrap: break-word;
}

.card-position {
  font-size: 13px;
  color: var(--text-secondary);
  margin-bottom: 4px;
  overflow-wrap: break-word;
}

.card-meta {
  font-size: 11px;
  margin-top: 4px;
  overflow-wrap: break-word;
}

.card-salary {
  color: var(--accent);
}

.card-url {
  color: var(--text-muted);
  display: flex;
  align-items: flex-start;
  gap: 4px;
}

.card-url span {
  overflow-wrap: break-word;
  word-break: break-all;
}

.link-icon {
  flex-shrink: 0;
  width: 12px;
  height: 12px;
  margin-top: 2px;
  opacity: 0.6;
}

.card-notes {
  color: var(--text-muted);
  font-style: italic;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
