<template>
  <div class="modal-backdrop" @click.self="$emit('close')">
    <div class="modal-box">
      <h3>{{ isEdit ? "编辑投递" : "添加投递" }}</h3>
      <form @submit.prevent="handleSubmit" class="card-form">
        <label class="field">
          <span>公司名称 *</span>
          <input v-model="form.company" required placeholder="例：字节跳动" />
        </label>
        <label class="field">
          <span>岗位名称 *</span>
          <input v-model="form.position" required placeholder="例：前端开发实习生" />
        </label>
        <label class="field">
          <span>状态</span>
          <select v-model="form.status">
            <option v-for="col in store.columns" :key="col.id" :value="col.id">{{ col.title }}</option>
          </select>
        </label>
        <label class="field">
          <span>薪资范围</span>
          <input v-model="form.salary" placeholder="例：200-300/天" />
        </label>
        <label class="field">
          <span>投递链接</span>
          <input v-model="form.url" placeholder="https://..." />
        </label>
        <label class="field">
          <span>备注</span>
          <textarea v-model="form.notes" rows="3" placeholder="面试时间、联系人等..."></textarea>
        </label>

        <div class="form-actions">
          <button type="button" class="btn" @click="$emit('close')">取消</button>
          <button type="submit" class="btn btn-primary" :disabled="submitting">
            {{ isEdit ? "保存" : "创建" }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from "vue";
import { useApplicationsStore } from "../stores/applications";

const props = defineProps({
  application: { type: Object, default: null },
});

const emit = defineEmits(["close", "saved"]);

const store = useApplicationsStore();
const isEdit = !!props.application;
const submitting = ref(false);

const form = reactive({
  company: props.application?.company || "",
  position: props.application?.position || "",
  status: props.application?.status || "wishlist",
  salary: props.application?.salary || "",
  url: props.application?.url || "",
  notes: props.application?.notes || "",
});

async function handleSubmit() {
  submitting.value = true;
  try {
    if (isEdit) {
      await store.updateApplication(props.application.id, { ...form });
    } else {
      await store.createApplication({ ...form });
    }
    emit("saved");
    emit("close");
  } catch {
    // handled in store
  } finally {
    submitting.value = false;
  }
}
</script>

<style scoped>
h3 {
  font-size: 20px;
  margin-bottom: 24px;
  overflow-wrap: break-word;
}

.card-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 13px;
  color: var(--text-secondary);
}

.field input,
.field select,
.field textarea {
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  background: var(--bg-page);
  font-size: 14px;
  color: var(--text-primary);
  outline: none;
}

.field input:focus,
.field select:focus,
.field textarea:focus {
  border-color: var(--accent);
}

.form-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  padding-top: 8px;
}
</style>
