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
				'Documentation for Stream Studio apps: turn your iPhone into a live camera, or share your phone screen to OBS, vMix, Zoom and more.',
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
						{
							label: 'Overview', slug: 'ndi-camera',
							translations: { fr: 'Présentation', de: 'Übersicht', es: 'Descripción general', it: 'Panoramica', pt: 'Visão geral', ja: '概要', 'zh-CN': '概览' },
						},
						{
							label: 'Connect your software',
							translations: { fr: 'Connecter votre logiciel', de: 'Software verbinden', es: 'Conectar tu software', it: 'Collega il tuo software', pt: 'Conectar seu software', ja: 'ソフトウェアに接続', 'zh-CN': '连接你的软件' },
							items: [
								'ndi-camera/tutorial-obs',
								'ndi-camera/tutorial-vmix',
								'ndi-camera/obs',
								'ndi-camera/vmix-wirecast-tricaster',
								'ndi-camera/zoom-teams-meet',
								'ndi-camera/rtsp-vlc',
								'ndi-camera/browser',
							],
						},
						{
							label: 'Use the app',
							translations: { fr: "Utiliser l'app", de: 'Die App verwenden', es: 'Usar la app', it: "Usare l'app", pt: 'Usar o app', ja: 'アプリの使い方', 'zh-CN': '使用应用' },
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
				{
					label: 'NDI ScreenShare',
					items: [
						{
							label: 'Overview', slug: 'ndi-screenshare',
							translations: { fr: 'Présentation', de: 'Übersicht', es: 'Descripción general', it: 'Panoramica', pt: 'Visão geral', ja: '概要', 'zh-CN': '概览' },
						},
						'ndi-screenshare/sources',
						{
							label: 'Connect your software',
							translations: { fr: 'Connecter votre logiciel', de: 'Software verbinden', es: 'Conectar tu software', it: 'Collega il tuo software', pt: 'Conectar seu software', ja: 'ソフトウェアに接続', 'zh-CN': '连接你的软件' },
							items: [
								'ndi-screenshare/tutorial-obs',
								'ndi-screenshare/tutorial-vmix',
								'ndi-screenshare/obs',
								'ndi-screenshare/vmix-wirecast',
								'ndi-screenshare/web-viewer',
							],
						},
						'ndi-screenshare/troubleshooting',
						'ndi-screenshare/pro',
					],
				},
				{
					label: 'Rusty Baron',
					translations: { fr: 'Baron Rouille' },
					items: [
						{
							label: 'Privacy', slug: 'rusty-baron/privacy',
							translations: { fr: 'Confidentialité', de: 'Datenschutz', es: 'Privacidad', it: 'Privacy', pt: 'Privacidade', ja: 'プライバシー', 'zh-CN': '隐私' },
						},
					],
				},
				{
					label: 'Garde ton sérieux !',
					items: [
						{
							label: 'Privacy', slug: 'garde-ton-serieux/privacy',
							translations: { fr: 'Confidentialité', de: 'Datenschutz', es: 'Privacidad', it: 'Privacy', pt: 'Privacidade', ja: 'プライバシー', 'zh-CN': '隐私' },
						},
					],
				},
				{
					label: 'Teinto',
					items: [
						{
							label: 'Privacy', slug: 'teinto/privacy',
							translations: { fr: 'Confidentialité', de: 'Datenschutz', es: 'Privacidad', it: 'Privacy', pt: 'Privacidade', ja: 'プライバシー', 'zh-CN': '隐私' },
						},
					],
				},
				{
					label: 'Tailbrush',
					items: [
						{
							label: 'Privacy', slug: 'tailbrush/privacy',
							translations: { fr: 'Confidentialité', de: 'Datenschutz', es: 'Privacidad', it: 'Privacy', pt: 'Privacidade', ja: 'プライバシー', 'zh-CN': '隐私' },
						},
					],
				},
				{
					label: 'SSH & Telnet Remote',
					items: [
						{
							label: 'Overview', slug: 'sshremote',
							translations: { fr: 'Présentation', de: 'Übersicht', es: 'Descripción general', it: 'Panoramica', pt: 'Visão geral', ja: '概要', 'zh-CN': '概览' },
						},
						{
							label: 'Privacy', slug: 'sshremote/privacy',
							translations: { fr: 'Confidentialité', de: 'Datenschutz', es: 'Privacidad', it: 'Privacy', pt: 'Privacidade', ja: 'プライバシー', 'zh-CN': '隐私' },
						},
					],
				},
				{
					label: 'RemoteDesk',
					items: [
						{
							label: 'Overview', slug: 'remotedesk',
							translations: { fr: 'Présentation', de: 'Übersicht', es: 'Descripción general', it: 'Panoramica', pt: 'Visão geral', ja: '概要', 'zh-CN': '概览' },
						},
						{
							label: 'Privacy', slug: 'remotedesk/privacy',
							translations: { fr: 'Confidentialité', de: 'Datenschutz', es: 'Privacidad', it: 'Privacy', pt: 'Privacidade', ja: 'プライバシー', 'zh-CN': '隐私' },
						},
					],
				},
				// Future products get their own group here, for example:
				// { label: 'Media Server', items: [{ autogenerate: { directory: 'media-server' } }] },
			],
		}),
	],
});
