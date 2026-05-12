<template>
  <div
    class="kanban-card"
    draggable="true"
    @dragstart="$emit('dragStart', $event, application.id)"
    @click="$emit('click', application)"
  >
    <div class="card-company">{{ application.company }}</div>
    <div class="card-position">{{ application.position }}</div>
    <div v-if="application.salary" class="card-salary">{{ application.salary }}</div>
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
  color: var(--text-primary);
  margin-bottom: 2px;
}

.card-position {
  font-size: 13px;
  color: var(--text-secondary);
}

.card-salary {
  font-size: 12px;
  color: var(--accent);
  margin-top: 6px;
}
</style>
