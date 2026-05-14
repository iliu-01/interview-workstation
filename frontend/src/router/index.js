import { createRouter, createWebHistory } from "vue-router";

const routes = [
  {
    path: "/login",
    name: "Login",
    component: () => import("../views/LoginPage.vue"),
  },
  {
    path: "/board",
    name: "Board",
    component: () => import("../views/BoardPage.vue"),
  },
  {
    path: "/admin",
    name: "Admin",
    component: () => import("../views/AdminPage.vue"),
  },
  {
    path: "/:pathMatch(.*)*",
    redirect: "/board",
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to) => {
  const token = localStorage.getItem("token");
  if (to.name !== "Login" && !token) {
    return { name: "Login" };
  }
  if (to.name === "Login" && token) {
    return { name: "Board" };
  }
});

export default router;
