import { createRouter, createWebHistory } from 'vue-router'

const routes = [
	{
		path: '/',
		name: 'Home',
		component: () => import('@/pages/Home.vue'),
	},
	{
		path: '/article/:route', // <-- Capture le titre/slug de l'article
		name: 'ArticleDetail',
		component: () => import('@/pages/ArticleDetail.vue'),
		props: true, // Permet de passer :route comme une prop au composant
	},
]

let router = createRouter({
	// Si ton site est sur localhost:8080/frontend/, mets '/frontend/'
	// Si c'est juste localhost:8080/, laisse '/'
	history: createWebHistory('/'),
	routes,
})

export default router
