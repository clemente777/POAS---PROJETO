
/*
|--------------------------------------------------------------------------
| Arquivo: vite.config.js
| Projeto: Petonline24h
|--------------------------------------------------------------------------
|
| Finalidade:
| Configurar o Vite para desenvolvimento e compilação do frontend.
|
| Responsabilidades:
| - Integrar o React ao ambiente Vite.
| - Configurar a geração da versão de produção.
| - Habilitar os recursos de Progressive Web App (PWA).
| - Gerar e registrar o Service Worker.
| - Permitir o acesso ao frontend pela rede local.
|
| Tecnologias:
| - Vite: ferramenta de desenvolvimento e build.
| - React: biblioteca para construção da interface.
| - vite-plugin-pwa: integração e configuração do PWA.
|
|--------------------------------------------------------------------------
*/

// Importa a função responsável por definir a configuração do Vite.
import { defineConfig } from 'vite'

// Importa o plugin responsável pela integração do React com o Vite.
import react from '@vitejs/plugin-react'

// Importa o plugin responsável pela configuração do Progressive Web App.
import { VitePWA } from 'vite-plugin-pwa'

/*
|--------------------------------------------------------------------------
| CONFIGURAÇÃO PRINCIPAL DO VITE
|--------------------------------------------------------------------------
|
| A função defineConfig organiza as configurações utilizadas pelo Vite.
|
| A propriedade plugins registra os plugins responsáveis pela integração
| do React e pela geração dos recursos necessários ao funcionamento do PWA.
|
|--------------------------------------------------------------------------
*/

export default defineConfig({
  /*
  |--------------------------------------------------------------------------
  | PLUGINS
  |--------------------------------------------------------------------------
  |
  | React:
  | Habilita o processamento dos componentes React e arquivos JSX.
  |
  | VitePWA:
  | Configura os recursos do Progressive Web App, incluindo o registro
  | automático do Service Worker e a atualização da aplicação instalada.
  |
  |--------------------------------------------------------------------------
  */

  plugins: [
    react(),

    VitePWA({
      // Atualiza automaticamente o Service Worker quando uma nova versão
      // da aplicação estiver disponível.
      registerType: 'autoUpdate',

      // Injeta automaticamente o código responsável pelo registro
      // do Service Worker na aplicação.
      injectRegister: 'auto',

      // Utiliza o arquivo manifest.webmanifest já existente na pasta public.
      // Evita gerar um segundo manifesto com configurações diferentes.
      manifest: false,

      // Define os arquivos estáticos adicionais que devem ser considerados
      // durante a geração da versão de produção do PWA.
      includeAssets: [
        'favicon.svg',
        'apple-touch-icon.png',
        'icon-192.png',
        'icon-512.png',
      ],

      /*
      |--------------------------------------------------------------------------
      | CONFIGURAÇÃO DO WORKBOX
      |--------------------------------------------------------------------------
      |
      | O Workbox é responsável por auxiliar na geração do Service Worker
      | e no gerenciamento dos recursos armazenados em cache.
      |
      |--------------------------------------------------------------------------
      */

      workbox: {
        // Define os tipos de arquivos que serão incluídos no pré-cache.
        globPatterns: ['**/*.{js,css,html,ico,png,svg,webp,woff2}'],

        // Direciona as navegações para o arquivo principal da aplicação.
        // Isso permite o funcionamento das rotas do React Router.
        navigateFallback: 'index.html',

        // Remove caches antigos que não são mais utilizados pela aplicação.
        cleanupOutdatedCaches: true,
      },
    }),
  ],

  /*
  |--------------------------------------------------------------------------
  | SERVIDOR DE DESENVOLVIMENTO
  |--------------------------------------------------------------------------
  |
  | host: true
  | Permite acessar o frontend por outros dispositivos conectados
  | à mesma rede local, como celulares e tablets.
  |
  | port: 5173
  | Define a porta utilizada pelo servidor de desenvolvimento.
  |
  |--------------------------------------------------------------------------
  */

  server: {
    host: true,
    port: 5173,
  },
})
