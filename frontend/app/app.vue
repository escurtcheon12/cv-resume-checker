<template>
  <div class="min-h-screen bg-gray-50 text-gray-800 font-sans">
    <div class="max-w-3xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
      <div class="text-center mb-10">
        <h1 class="text-3xl font-bold text-gray-900 mb-2">
          CV / Resume Checker
        </h1>
        <p class="text-gray-600">
          Analisis instan CV Anda dengan AI. Gratis, cepat, dan aman (tidak ada
          data yang disimpan).
        </p>
      </div>

      <div
        v-if="!isLoading && !result"
        class="bg-white rounded-xl shadow-sm border border-gray-200 p-8"
      >
        <div
          class="border-2 border-dashed rounded-lg p-12 text-center transition-colors"
          :class="
            isDragging
              ? 'border-blue-500 bg-blue-50'
              : 'border-gray-300 hover:border-blue-400 hover:bg-gray-50'
          "
          @dragover.prevent="isDragging = true"
          @dragleave.prevent="isDragging = false"
          @drop.prevent="handleDrop"
        >
          <svg
            class="mx-auto h-12 w-12 text-gray-400 mb-4"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
            />
          </svg>
          <h3 class="text-lg font-medium text-gray-900 mb-1">
            Drag & drop file CV Anda di sini
          </h3>
          <p class="text-sm text-gray-500 mb-4">atau</p>
          <label
            class="cursor-pointer bg-blue-600 hover:bg-blue-700 text-white py-2 px-4 rounded-md font-medium transition-colors"
          >
            Pilih File
            <input
              type="file"
              class="hidden"
              accept=".pdf,.docx"
              @change="handleFileSelect"
            />
          </label>
          <p class="text-xs text-gray-500 mt-4">
            Hanya mendukung PDF & DOCX (Maks. 2MB)
          </p>
        </div>

        <div
          v-if="errorMessage"
          class="mt-4 p-3 bg-red-50 text-red-700 rounded-md text-sm text-center"
        >
          {{ errorMessage }}
        </div>
      </div>

      <div
        v-else-if="isLoading"
        class="bg-white rounded-xl shadow-sm border border-gray-200 p-12 text-center"
      >
        <div
          class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"
        ></div>
        <h3 class="text-lg font-medium text-gray-900 mb-2">
          {{ loadingMessage }}
        </h3>
        <p class="text-sm text-gray-500">
          Mohon tunggu sebentar, ini mungkin memakan waktu beberapa detik.
        </p>
      </div>

      <div v-else-if="result" class="space-y-6">
        <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div class="flex flex-col md:flex-row items-center gap-6">
            <div
              class="flex-shrink-0 flex flex-col items-center justify-center w-32 h-32 rounded-full border-8"
              :class="scoreColorClass"
            >
              <span class="text-4xl font-bold text-gray-800">{{
                result.score
              }}</span>
              <span class="text-sm text-gray-500 font-medium">/ 100</span>
            </div>
            <div>
              <h2 class="text-xl font-bold text-gray-900 mb-2">Ringkasan</h2>
              <p class="text-gray-700 leading-relaxed">{{ result.summary }}</p>
            </div>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <h3
              class="text-lg font-bold text-green-700 flex items-center gap-2 mb-4"
            >
              <svg
                class="w-5 h-5"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M5 13l4 4L19 7"
                ></path>
              </svg>
              Kekuatan (Strengths)
            </h3>
            <ul class="space-y-2">
              <li
                v-for="(item, index) in result.strengths"
                :key="index"
                class="flex gap-2 text-gray-700"
              >
                <span class="text-green-500 mt-1">•</span>
                <span>{{ item }}</span>
              </li>
            </ul>
          </div>

          <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <h3
              class="text-lg font-bold text-red-700 flex items-center gap-2 mb-4"
            >
              <svg
                class="w-5 h-5"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"
                ></path>
              </svg>
              Kekurangan (Gaps)
            </h3>
            <ul class="space-y-2">
              <li
                v-for="(item, index) in result.gaps"
                :key="index"
                class="flex gap-2 text-gray-700"
              >
                <span class="text-red-500 mt-1">•</span>
                <span>{{ item }}</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h3
            class="text-lg font-bold text-blue-700 flex items-center gap-2 mb-4"
          >
            <svg
              class="w-5 h-5"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                stroke-width="2"
                d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
              ></path>
            </svg>
            Saran Perbaikan (Actionable Advice)
          </h3>
          <ul class="space-y-2">
            <li
              v-for="(item, index) in result.advice"
              :key="index"
              class="flex gap-2 text-gray-700"
            >
              <span class="text-blue-500 mt-1">→</span>
              <span>{{ item }}</span>
            </li>
          </ul>
        </div>

        <div class="text-center pt-4">
          <button
            @click="resetForm"
            class="bg-gray-800 hover:bg-gray-900 text-white py-3 px-8 rounded-md font-medium transition-colors shadow-sm"
          >
            Periksa CV Lainnya
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from "vue";

const isDragging = ref(false);
const isLoading = ref(false);
const errorMessage = ref("");
const result = ref(null);
const loadingMessage = ref("Mengekstrak isi CV...");

const loadingMessages = [
  "Mengekstrak isi CV...",
  "Menganalisis dengan AI...",
  "Menyusun skor...",
  "Merangkum hasil...",
];

const scoreColorClass = computed(() => {
  if (!result.value) return "border-gray-200";
  const score = result.value.score;
  if (score >= 80) return "border-green-500 text-green-600";
  if (score >= 60) return "border-yellow-500 text-yellow-600";
  return "border-red-500 text-red-600";
});

const handleDrop = (e) => {
  isDragging.value = false;
  const files = e.dataTransfer.files;
  if (files.length) {
    processFile(files[0]);
  }
};

const handleFileSelect = (e) => {
  const files = e.target.files;
  if (files.length) {
    processFile(files[0]);
  }
};

const processFile = async (file) => {
  errorMessage.value = "";

  if (file.size > 2 * 1024 * 1024) {
    errorMessage.value = "Ukuran file terlalu besar. Maksimal 2MB.";
    return;
  }

  const allowedTypes = [
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application/msword",
  ];
  const fileExt = file.name.split(".").pop().toLowerCase();

  if (
    !allowedTypes.includes(file.type) &&
    !["pdf", "docx", "doc"].includes(fileExt)
  ) {
    errorMessage.value =
      "Format file tidak didukung. Harap unggah PDF atau DOCX.";
    return;
  }

  isLoading.value = true;

  let messageIndex = 0;
  const messageInterval = setInterval(() => {
    messageIndex = (messageIndex + 1) % loadingMessages.length;
    loadingMessage.value = loadingMessages[messageIndex];
  }, 2000);

  try {
    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch("http://localhost:5000/api/analyze-cv", {
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Terjadi kesalahan saat menganalisis CV.");
    }

    result.value = data;
  } catch (error) {
    errorMessage.value =
      error.message || "Gagal terhubung ke server. Pastikan backend berjalan.";
  } finally {
    clearInterval(messageInterval);
    isLoading.value = false;
    loadingMessage.value = loadingMessages[0];
  }
};

const resetForm = () => {
  result.value = null;
  errorMessage.value = "";
};
</script>
