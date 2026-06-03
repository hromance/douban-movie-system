<template>
  <div class="favorite-page">
    <div class="page-header">
      <button class="back-btn" @click="$router.push('/home')">← 返回首页</button>
      <h2>我的收藏</h2>
    </div>
    <div class="empty-state">
      <div class="empty-icon">❤️</div>
      <p>暂无收藏的电影</p>
      <span>去电影列表浏览并收藏你喜欢的电影</span>
    </div>
  </div>
</template>

<style scoped>
.favorite-page {
  min-height: 100vh;
  padding: 32px 24px;
  max-width: 960px;
  margin: 0 auto;
}
.page-header {
  margin-bottom: 28px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.page-header h2 {
  font-size: 24px;
  font-weight: 700;
  background: linear-gradient(135deg,#6366f1,#8b5cf6,#a855f7);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.back-btn {
  background: #1e2438;
  border: 1px solid rgba(255,255,255,0.06);
  color: #9ca3af;
  padding: 8px 16px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 13px;
  font-family: inherit;
  transition: all 0.2s;
}
.back-btn:hover { background: #1f2537; color: #f1f3f5; }
.empty-state {
  text-align: center;
  padding: 80px 20px;
  background: linear-gradient(145deg,#1a1f2e,#131826);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 14px;
  box-shadow: 0 4px 24px rgba(0,0,0,0.3);
}
.empty-icon { font-size: 64px; margin-bottom: 16px; }
.empty-state p {
  font-size: 18px;
  color: #f1f3f5;
  font-weight: 600;
  margin-bottom: 8px;
}
.empty-state span {
  color: #6b7280;
  font-size: 14px;
}
</style>
