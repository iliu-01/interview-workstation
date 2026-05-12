<template>
  <div class="kanban-board-wrapper">
    <div class="board-toolbar">
      <button class="btn btn-primary" @click="$emit('add')">+ 添加投递</button>
    </div>
    <div class="kanban-board">
      <KanbanColumn
        v-for="col in store.columns"
        :key="col.id"
        :column="col"
        :apps="store.appsByStatus(col.id)"
        @dragStart="onDragStart"
        @drop="onDrop"
        @cardClick="$emit('cardClick', $event)"
      />
    </div>
  </div>
</template>

<script setup>
import KanbanColumn from "./KanbanColumn.vue";
import { useApplicationsStore } from "../stores/applications";

const store = useApplicationsStore();
const emit = defineEmits(["add", "cardClick"]);

let dragId = null;

function onDragStart(event, id) {
  dragId = id;
  event.dataTransfer.effectAllowed = "move";
}

async function onDrop(status) {
  if (dragId) {
    try {
      await store.moveApplication(dragId, status);
    } catch {
      // store already rolled back
    }
  }
  dragId = null;
}
</script>

<style scoped>
.kanban-board-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.board-toolbar {
  padding: 16px 0;
}

.kanban-board {
  flex: 1;
  display: flex;
  gap: 16px;
  min-height: 0;
  overflow-x: auto;
}
</style>
