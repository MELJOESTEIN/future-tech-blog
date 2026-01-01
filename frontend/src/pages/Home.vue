<script setup>
import { createResource } from 'frappe-ui';

const articles = createResource( {
  url: 'tech_blog.api.get_published_articles',
  auto: true
} );
</script>

<template>
  <div class="max-w-6xl mx-auto py-12 px-6">
    <header class="text-center mb-16">
      <h1 class="text-5xl font-black text-gray-900 mb-4">Tech<span class="text-blue-600">Blog</span></h1>
      <p class="text-xl text-gray-500">Actualités, Auteurs & Expertise</p>
    </header>

    <div v-if="articles.loading" class="flex justify-center py-20">
      <div class="animate-spin rounded-full h-10 w-10 border-b-2 border-blue-600"></div>
    </div>

    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      <router-link v-for="article in articles.data" :key="article.name" :to="`/article/${article.route}`"
        class="group bg-white rounded-2xl shadow-sm hover:shadow-xl transition-all border border-gray-100 flex flex-col overflow-hidden">

        <div class="h-48 w-full bg-gray-200 overflow-hidden">
          <img v-if="article.cover_image" :src="article.cover_image"
            class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />
          <div v-else class="w-full h-full flex items-center justify-center text-4xl bg-gray-100">📝</div>
        </div>

        <div class="p-6 flex-1 flex flex-col">
          <div class="flex justify-between items-center mb-3">
            <span class="text-xs font-bold text-blue-600 uppercase">{{ article.category }}</span>
            <span class="text-xs text-gray-400">Par {{ article.author_name || article.author }}</span>
          </div>

          <h2 class="text-xl font-bold group-hover:text-blue-600 transition-colors mb-2">{{ article.title }}</h2>
          <p class="text-gray-500 text-sm line-clamp-2 mb-4">{{ article.abstract }}</p>

          <div v-if="article.tags" class="mt-auto">
            <span class="px-2 py-1 bg-gray-100 text-gray-600 text-[10px] rounded border border-gray-200">
              #{{ article.tags }}
            </span>
          </div>
        </div>
      </router-link>
    </div>
  </div>
</template>