export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        base: '#0B1120',
        surface: '#131B2E',
        border: '#1E293B',
        signal: '#34D399',
        watch: '#F59E0B',
        danger: '#F87171',
        ink: '#E2E8F0',
        muted: '#64748B',
      },
      fontFamily: {
        display: ['"Space Grotesk"', 'sans-serif'],
        body: ['Inter', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
    },
  },
  plugins: [],
}