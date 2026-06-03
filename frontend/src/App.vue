<template>
  <div id="app" class="dark-theme">
    <router-view />
  </div>
</template>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
:root {
  --bg-primary: #0b0e17;
  --bg-secondary: #111827;
  --bg-card: #1a1f2e;
  --bg-card-hover: #1f2537;
  --bg-elevated: #1e2438;
  --border-subtle: rgba(255,255,255,0.06);
  --border-accent: rgba(99,102,241,0.3);
  --text-primary: #f1f3f5;
  --text-secondary: #9ca3af;
  --text-muted: #6b7280;
  --accent-1: #6366f1;
  --accent-2: #8b5cf6;
  --accent-3: #a855f7;
  --rating-gold: #f59e0b;
  --gradient-main: linear-gradient(135deg,#6366f1,#8b5cf6,#a855f7);
  --shadow-card: 0 4px 24px rgba(0,0,0,0.3);
  --radius-md: 10px;
  --radius-lg: 14px;
}
body {
  font-family: 'Inter','Microsoft YaHei',-apple-system,BlinkMacSystemFont,sans-serif;
  background: var(--bg-primary);
  background-image:
    radial-gradient(ellipse 80% 50% at 50% -10%,rgba(99,102,241,0.08) 0%,transparent 60%),
    radial-gradient(ellipse 60% 40% at 80% 90%,rgba(139,92,246,0.06) 0%,transparent 50%);
  min-height: 100vh;
  color: var(--text-primary);
}
#app {
  min-height: 100vh;
}
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(99,102,241,0.3); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(99,102,241,0.5); }
</style>
