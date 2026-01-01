<script setup>
import { createResource } from 'frappe-ui';
import { useRoute } from 'vue-router';

const route = useRoute();
const article = createResource( {
  url: 'tech_blog.api.get_article_details',
  params: { route: route.params.route },
  auto: true,
  onSuccess: ( data ) =>
  {
    console.log( "Article chargé :", data );
  },
  onError: ( err ) =>
  {
    console.error( "Erreur détaillée :", err );
  }
} );
</script>

<template>
  <div class="min-h-screen bg-white">
    <div v-if="article.loading" class="flex justify-center py-40">
      <div class="animate-spin rounded-full h-10 w-10 border-b-2 border-blue-600"></div>
    </div>

    <article v-else-if="article.data" class="max-w-3xl mx-auto px-6 py-10">
      <header class="mb-10 text-center">
        <h1 class="text-5xl font-extrabold text-gray-900 mb-6">{{ article.data.title }}</h1>

        <div class="flex items-center justify-center space-x-3 text-gray-500">
          <div class="text-left text-sm">
            <p class="font-bold text-gray-900">Par {{ article.data.author_name || article.data.author }}</p>
            <p>{{ article.data.published_date }} • {{ article.data.category }}</p>
          </div>
        </div>
      </header>

      <img v-if="article.data.cover_image" :src="article.data.cover_image" class="w-full rounded-3xl mb-12 shadow-lg" />

      <div class="prose max-w-none" v-html="article.data.content"></div>

      <div v-if="article.data.tags" class="mt-10 pt-6 border-t">
        <span class="text-sm text-gray-500">Tag : </span>
        <span class="bg-blue-50 text-blue-600 px-3 py-1 rounded-full text-xs font-semibold">
          {{ article.data.tags }}
        </span>
      </div>
    </article>

    <div v-else class="text-center py-20">
      <p class="text-gray-500">Impossible de charger l'article.</p>
      <router-link to="/" class="text-blue-600 underline">Retour à l'accueil</router-link>
    </div>
  </div>
</template>