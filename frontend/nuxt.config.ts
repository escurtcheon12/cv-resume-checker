// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  app: {
    head: {
      title: "CV Resume Checker",
      // Optional: adds a template like "Page Name | My Site"
      // titleTemplate: "%s | CV Resume Checker",
    },
  },
  compatibilityDate: "2024-11-01",
  devtools: { enabled: true },
  modules: ["@nuxtjs/tailwindcss"],
});
