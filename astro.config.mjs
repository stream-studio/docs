// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightLinksValidator from 'starlight-links-validator';

// https://astro.build/config
export default defineConfig({
	site: 'https://docs.stream.studio',
	// No root locale: every page lives under /<lang>/. Visitors of / are sent to English.
	redirects: {
		'/': '/en/',
	},
	integrations: [
		starlight({
			title: 'Stream Studio Docs',
			description:
				'Documentation for Stream Studio apps: turn your iPhone into a live camera for OBS, vMix, Zoom and more.',
			plugins: [starlightLinksValidator()],
			// English is written first; other locales fall back to English until translated.
			defaultLocale: 'en',
			locales: {
				en: { label: 'English', lang: 'en' },
				fr: { label: 'Français', lang: 'fr' },
				de: { label: 'Deutsch', lang: 'de' },
				es: { label: 'Español', lang: 'es' },
				it: { label: 'Italiano', lang: 'it' },
				pt: { label: 'Português', lang: 'pt' },
				ja: { label: '日本語', lang: 'ja' },
				'zh-cn': { label: '简体中文', lang: 'zh-CN' },
			},
			sidebar: [
				{
					label: 'NDI Camera',
					items: [
						{ label: 'Overview', slug: 'ndi-camera' },
						{
							label: 'Connect your software',
							items: [
								'ndi-camera/obs',
								'ndi-camera/vmix-wirecast-tricaster',
								'ndi-camera/zoom-teams-meet',
								'ndi-camera/rtsp-vlc',
								'ndi-camera/browser',
							],
						},
						{
							label: 'Use the app',
							items: [
								'ndi-camera/remote-control',
								'ndi-camera/camera-settings',
								'ndi-camera/looks-and-luts',
								'ndi-camera/assists',
								'ndi-camera/audio',
								'ndi-camera/network',
								'ndi-camera/multicam',
							],
						},
						'ndi-camera/troubleshooting',
						'ndi-camera/pro',
					],
				},
				// Future products get their own group here, for example:
				// { label: 'Media Server', items: [{ autogenerate: { directory: 'media-server' } }] },
			],
		}),
	],
});
