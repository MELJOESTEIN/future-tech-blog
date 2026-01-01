<script setup>
import { createResource } from 'frappe-ui';
import { useRoute } from 'vue-router';

const route = useRoute();

const article = createResource( {
    url: 'tech_blog.api.get_article_details',
    params: { route: route.params.route },
    auto: true,
    cache: route.params.route // Aide à la gestion du cache par article
} );
</script>

<template>
    <div class="min-h-screen bg-white">
        <nav class="p-6 max-w-4xl mx-auto">
            <router-link to="/" class="text-blue-600 font-medium hover:underline">&larr; Retour au blog</router-link>
        </nav>

        <div v-if="article.loading" class="flex justify-center py-40">
            <div class="animate-spin rounded-full h-10 w-10 border-b-2 border-blue-600"></div>
        </div>

        <div v-else-if="article.error" class="text-center py-20">
            <p class="text-red-500 mb-4 font-bold">Impossible de charger l'article.</p>
            <router-link to="/" class="bg-gray-100 px-4 py-2 rounded-lg text-sm">Retour à l'accueil</router-link>
        </div>

        <article v-else-if="article.data" class="max-w-3xl mx-auto px-6 py-10">
            <header class="mb-10 text-center">
                <div v-if="article.data.tags" class="mb-4">
                    <span class="bg-blue-50 text-blue-600 px-3 py-1 rounded-full text-xs font-bold uppercase">
                        {{ article.data.tags }}
                    </span>
                </div>

                <h1 class="text-4xl md:text-6xl font-black text-gray-900 mb-6 leading-tight">
                    {{ article.data.title }}
                </h1>

                <div class="text-gray-500 text-sm">
                    Par <span
                        class="font-bold text-gray-900">{{ article.data.author_name || article.data.author }}</span>
                    • {{ article.data.published_date }}
                </div>
            </header>

            <img v-if="article.data.cover_image" :src="article.data.cover_image"
                class="w-full rounded-3xl mb-12 shadow-2xl object-cover max-h-[500px]" />

            <div class="article-body" v-html="article.data.content"></div>
        </article>
    </div>
</template>

<style scoped>
.article-body :deep(p) {
    @apply mb-6 text-lg leading-relaxed text-gray-700;
}

.article-body :deep(h2) {
    @apply text-2xl font-bold mt-10 mb-4 text-gray-900;
}

.article-body :deep(img) {
    @apply rounded-xl my-8 w-full shadow-md;
}

.article-body :deep(ul) {
    @apply list-disc ml-6 mb-6;
}
</style>