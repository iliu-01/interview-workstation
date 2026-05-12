# 面试工作台 — 样式遵循文档

## 设计方向：Warm Noir

**情绪定位**：深夜书房，台灯下的专注时刻。求职本身是焦虑的事，界面应该像一个安静的深夜角落——暗色环境让人专注，温暖的金色光芒像台灯一样指向重要信息。

**核心理念**：暗色优先（Dark mode first），暖色调打破传统 dark mode 的冷酷感。咖啡 + 琥珀 + 皮革的质感组合。

---

## 色彩系统

### 背景层级（从深到浅）

| 变量 | 色值 | 用途 |
|------|------|------|
| `--bg-page` | `#161310` | 页面底色，最深 |
| `--bg-input` | `#1c1814` | 输入框背景 |
| `--bg-column` | `#1e1a16` | 看板列背景 |
| `--bg-card` | `#25211c` | 卡片 / 模态框背景 |
| `--bg-card-hover` | `#2d2822` | 卡片悬停 |

### 文字层级

| 变量 | 色值 | 用途 |
|------|------|------|
| `--text-primary` | `#e8e0d5` | 正文，暖羊皮纸色 |
| `--text-secondary` | `#a0968a` | 辅助文字 |
| `--text-muted` | `#6b6258` | 占位符 / 禁用态 |

### 强调色

| 变量 | 色值 | 用途 |
|------|------|------|
| `--accent` | `#d4a053` | 主按钮、链接、焦点环 |
| `--accent-hover` | `#e0b868` | 悬停态 |
| `--accent-glow` | `rgba(212,160,83,0.15)` | 发光效果 |
| `--accent-text` | `#161310` | 强调色背景上的文字 |

### 边框

| 变量 | 色值 | 用途 |
|------|------|------|
| `--border` | `#332e28` | 默认边框 |
| `--border-light` | `#3d3730` | 较亮边框（弹窗） |
| `--border-accent` | `#5a4a32` | 悬停/激活边框 |

### 状态色

| 状态 | 变量 | 色值 | 含义 |
|------|------|------|------|
| 待投递 | `--status-wishlist` | `#8b7355` | 暖灰褐，中性 |
| 已投递 | `--status-applied` | `#d4a053` | 琥珀金，等待 |
| 面试中 | `--status-interview` | `#c97a4a` | 暖铜色，活跃 |
| Offer | `--status-offer` | `#7d9a5e` | 鼠尾草绿，成功 |
| 删除 | `--danger` | `#c56a6a` | 暖红，危险操作 |

---

## 字体

### 标题字体：Playfair Display

```css
font-family: "Playfair Display", "Noto Serif SC", serif;
font-weight: 500;
letter-spacing: -0.01em;
```

- 用于 `h1`—`h4`、卡片公司名、logo
- 优雅的 Didone 风格衬线，笔画粗细对比大，有高端杂志感
- 只在标题处用，正文不用

### 正文字体：Crimson Text

```css
font-family: "Crimson Text", "Noto Serif SC", serif;
```

- 用于 body、段落、表单、按钮
- 温暖的 Garalde 风格衬线，可读性好，与 Playfair Display 搭配和谐
- 中文回退 `Noto Serif SC`

### 字号阶梯

| 层级 | 大小 | 用途 |
|------|------|------|
| Display | 32px | 登录页标题 |
| h2 | 24px | 弹窗标题 |
| h3 | 20px | 区块标题 |
| h4 / card-title | 15px | 卡片公司名 |
| body | 16px | 正文 |
| body-sm | 14px | 按钮、表格、表单 |
| caption | 13px | 辅助信息 |
| badge | 11px | 状态标签 |

---

## 阴影

所有阴影采用暖黑而非纯黑 `rgba(0,0,0,x)`：

| 变量 | 值 | 用途 |
|------|-----|------|
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.3)` | 卡片 |
| `--shadow-md` | `0 2px 8px rgba(0,0,0,0.4)` | 卡片悬停 |
| `--shadow-lg` | `0 8px 32px rgba(0,0,0,0.5)` | 弹窗 |
| `--shadow-glow` | `0 0 20px var(--accent-glow)` | 主按钮发光 |

---

## 圆角

| 变量 | 值 | 用途 |
|------|-----|------|
| `--radius-sm` | `4px` | 焦点环、小标签 |
| `--radius` | `8px` | 卡片、按钮、输入框 |
| `--radius-lg` | `12px` | 弹窗、大卡片 |

---

## 动画

| 名称 | 时长 | 缓动 | 用途 |
|------|------|------|------|
| `fadeIn` | 0.2s | ease-out | 遮罩层出现 |
| `modalIn` | 0.25s | ease-out | 弹窗弹出（上移 + 缩放） |
| `slideUp` | 0.3s | ease-out | Toast 出现 |
| `shimmer` | 1.5s | infinite | 骨架屏加载 |
| Hover 过渡 | 0.2s | ease-out | 按钮、输入框、链接 |

---

## 按钮规范

| 类名 | 场景 | 视觉特征 |
|------|------|----------|
| `.btn` | 默认操作 | 深色背景 + 边框 |
| `.btn-primary` | 主操作 | 琥珀金底色 + 发光阴影 |
| `.btn-danger` | 删除等危险操作 | 暖红色边框 |
| `.btn-ghost` | 次要操作 | 无边框透明背景 |

所有按钮 hover 时边框变亮，active 时 `scale(0.975)` 给微反馈。

---

## 输入框规范

- 背景：`var(--bg-input)`，比卡片略深
- 边框：`var(--border)`
- 聚焦时：边框变为 `var(--accent)` + `box-shadow` 发光
- placeholder：`var(--text-muted)`
- 下拉框：自定义下拉箭头（琥珀灰色 SVG）

---

## 状态徽章

使用 `.status-badge` 基类 + 状态修饰类：

```html
<span class="status-badge status-badge--interview">面试中</span>
```

| 修饰类 | 背景 | 文字色 |
|--------|------|--------|
| `--wishlist` | 20% 暖褐 | `#8b7355` |
| `--applied` | 20% 琥珀 | `#d4a053` |
| `--interview` | 20% 铜色 | `#c97a4a` |
| `--offer` | 20% 橄榄绿 | `#7d9a5e` |

---

## 视觉效果

### 纹理叠加
- `body::before`：SVG noise 纹理，不透明度 3.5%，覆盖全页面，模拟纸张质感
- `body::after`：径向渐变暖色光晕，位于页面上方中央，模拟台灯光源

### 滚动条
- 宽度 6px，深色主题，与整体统一

### 选中文本
- 琥珀色背景 + 金色文字

### 焦点环
- 2px 琥珀金实线，替代浏览器默认蓝色焦点环

---

## 组件样式协作

Vue 组件通过 scoped style 引用 CSS 变量：

```vue
<style scoped>
.my-component {
  background: var(--bg-card);
  border: 1px solid var(--border);
  color: var(--text-primary);
}

.my-component:hover {
  background: var(--bg-card-hover);
}
</style>
```

**规则**：
1. 永远使用 CSS 变量，不写硬编码颜色
2. 背景色用 `--bg-*` 系列
3. 文字色用 `--text-*` 系列
4. 边框用 `--border` 系列
5. 强调用 `--accent` / `--accent-hover`

---

## 暗色模式相关

本项目是**暗色优先**设计。目前不提供亮色切换。

如需后续添加亮色模式：

```css
[data-theme="light"] {
  --bg-page: #faf8f5;
  --bg-card: #fffefc;
  /* ... 其他变量覆写 */
}
```
