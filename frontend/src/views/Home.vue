<template>
  <div class="home-page">
    <div class="home-header">
      <div class="home-header-content">
        <h1>豆瓣电影分析系统</h1>
        <p>电影数据管理与可视化分析平台</p>
      </div>
    </div>
    <div class="home-nav-grid">
      <div class="nav-card" @click="$router.push('/movies')">
        <div class="nav-icon">🎬</div>
        <h3>电影列表</h3>
        <p>浏览和管理所有电影数据</p>
      </div>
      <div class="nav-card" @click="$router.push('/statistics')">
        <div class="nav-icon">📊</div>
        <h3>数据分析</h3>
        <p>电影评分、年份、地区分析</p>
      </div>
      <div class="nav-card" @click="$router.push('/favorite')">
        <div class="nav-icon">❤️</div>
        <h3>我的收藏</h3>
        <p>管理您的电影收藏列表</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.home-page {
  min-height: 100vh;
  padding: 40px 24px;
}
.home-header {
  text-align: center;
  margin-bottom: 60px;
  animation: fadeIn 0.6s ease-out;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
.home-header-content h1 {
  font-size: 36px;
  font-weight: 800;
  background: linear-gradient(135deg,#6366f1,#8b5cf6,#a855f7);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 12px;
}
.home-header-content p {
  color: #9ca3af;
  font-size: 16px;
}
.home-nav-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 24px;
  max-width: 960px;
  margin: 0 auto;
}
.nav-card {
  background: linear-gradient(145deg,#1a1f2e,#131826);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 18px;
  padding: 36px 28px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4,0,0.2,1);
  text-align: center;
  position: relative;
  overflow: hidden;
}
.nav-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 3px;
  background: linear-gradient(135deg,#6366f1,#8b5cf6,#a855f7);
  opacity: 0;
  transition: opacity 0.3s ease;
}
.nav-card:hover {
  transform: translateY(-6px);
  border-color: rgba(99,102,241,0.3);
  box-shadow: 0 12px 40px rgba(99,102,241,0.15);
}
.nav-card:hover::before { opacity: 1; }
.nav-icon {
  font-size: 48px;
  margin-bottom: 16px;
}
.nav-card h3 {
  font-size: 20px;
  font-weight: 700;
  color: #f1f3f5;
  margin-bottom: 8px;
}
.nav-card p {
  color: #9ca3af;
  font-size: 14px;
}
</style>
