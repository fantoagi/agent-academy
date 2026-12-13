import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://fantoagi.github.io',
  base: '/agent-academy',
  integrations: [
    starlight({
      title: 'Agent 学院',
      description: '从 Agent 到 AGI 的一线拆解与实战 — 一站式 AI Agent 产品与工程学习平台',
      defaultLocale: 'root',
      locales: {
        root: {
          label: '简体中文',
          lang: 'zh-CN',
        },
      },
      logo: {
        dark: './src/assets/brand/af-icon-dark.png',
        light: './src/assets/brand/af-icon-light.png',
        alt: 'Agent范 · Agent 学院',
      },
      favicon: '/brand/af-icon-512.png',
      social: {
        github: 'https://github.com/fantoagi/agent-academy',
      },
      customCss: ['./src/styles/theme-4a.css'],
      components: {
        PageTitle: './src/components/overrides/LessonPageTitle.astro',
      },
      sidebar: [
        {
          label: '学习路线',
          items: [
            { label: '按目标选路线（必读）', slug: 'paths/choose-your-path' },
          ],
        },
        {
          label: '产品落地篇（13 讲）',
          autogenerate: { directory: 'product' },
        },
        {
          label: '工程深潜篇（14 讲）',
          autogenerate: { directory: 'engineering' },
        },
        {
          label: '4A 交互实验室与通关测验',
          autogenerate: { directory: 'labs' },
        },
        {
          label: '实战项目阶梯（P01–P04）',
          autogenerate: { directory: 'projects' },
        },
        {
          label: '生产故障解剖室',
          autogenerate: { directory: 'postmortems' },
        },
      ],
    }),
  ],
});
