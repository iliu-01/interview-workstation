<template>
  <div class="modal-backdrop" @click.self="$emit('close')">
    <div class="modal-box">
      <div v-if="!editing">
        <div class="detail-header">
          <h3>{{ application.company }}</h3>
          <span class="status-badge" :style="{ background: statusColor }">{{ statusLabel }}</span>
        </div>
        <div class="detail-body">
          <div class="detail-row"><span class="label">岗位</span> {{ application.position }}</div>
          <div v-if="application.salary" class="detail-row"><span class="label">薪资</span> {{ application.salary }}</div>
          <div v-if="application.url" class="detail-row"><span class="label">链接</span> <a :href="application.url" target="_blank">{{ application.url }}</a></div>
          <div v-if="application.notes" class="detail-row"><span class="label">备注</span> {{ application.notes }}</div>
        </div>
        <div class="detail-actions">
          <button class="btn" @click="editing = true">编辑</button>
          <button class="btn btn-danger" @click="handleDelete">删除</button>
          <button class="btn" @click="$emit('close')">关闭</button>
        </div>
      </div>
      <CardFormModal
        v-else
        :application="application"
        @close="editing = false"
        @saved="$emit('updated')"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from "vue";
import { useApplicationsStore } from "../stores/applications";
import CardFormModal from "./CardFormModal.vue";

const props = defineProps({
  application: { type: Object, required: true },
});

const emit = defineEmits(["close", "updated"]);

const store = useApplicationsStore();
const editing = ref(false);

const columnMap = {
  wishlist: "待投递",
  applied: "已投递",
  interview: "面试中",
  offer: "Offer",
};

const colorMap = {
  wishlist: "var(--muted)",
  applied: "var(--warning)",
  interview: "var(--accent)",
  offer: "var(--success)",
};

const statusLabel = computed(() => columnMap[props.application.status] || "未知");
const statusColor = computed(() => colorMap[props.application.status] || "var(--text-muted)");

async function handleDelete() {
  if (!confirm("确认删除这条投递记录？")) return;
  await store.deleteApplication(props.application.id);
  emit("close");
}
</script>

<style scoped>
.detail-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
  overflow-wrap: break-word;
}

.detail-header h3 {
  font-size: 22px;
  margin-bottom: 0;
  overflow-wrap: break-word;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  color: #f5efe6;
}

.detail-body {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 24px;
}

.detail-row {
  font-size: 14px;
  color: var(--text-primary);
  overflow-wrap: break-word;
}

.detail-row .label {
  display: inline-block;
  width: 48px;
  color: var(--text-secondary);
  font-size: 12px;
}

.detail-actions {
  display: flex;
  gap: 8px;
  padding-top: 8px;
  border-top: 1px solid var(--border);
}
</style>
