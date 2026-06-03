<template>
  <div class="statistics-page">
    <div class="page-header">
      <button class="back-btn" @click="$router.push('/home')">← 返回首页</button>
      <h2>数据分析</h2>
    </div>
    <div class="stats-container">
      <div class="stat-section">
        <div class="stat-section-header">
          <span class="section-icon">📊</span>
          <h3>评分分析</h3>
        </div>
        <div class="chart-wrapper">
          <ScoreChart />
        </div>
      </div>
      <div class="stat-section">
        <div class="stat-section-header">
          <span class="section-icon">📈</span>
          <h3>年份趋势</h3>
        </div>
        <div class="chart-wrapper">
          <YearChart />
        </div>
      </div>
      <div class="stat-section">
        <div class="stat-section-header">
          <span class="section-icon">🌍</span>
          <h3>地区分析</h3>
        </div>
        <div class="chart-wrapper">
          <RegionChart />
        </div>
      </div>
      <div class="stat-section">
        <div class="stat-section-header">
          <span class="section-icon">🏆</span>
          <h3>Top20 排名</h3>
        </div>
        <div class="chart-wrapper">
          <TopMovieChart />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import ScoreChart from './ScoreChart.vue'
import YearChart from './YearChart.vue'
import RegionChart from './RegionChart.vue'
import TopMovieChart from './TopMovieChart.vue'
</script>

<style scoped>
.statistics-page {
  min-height: 100vh;
  padding: 32px 24px;
  max-width: 1200px;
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
.stats-container {
  display: grid;
  gap: 24px;
}
.stat-section {
  background: linear-gradient(145deg,#1a1f2e,#131826);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 14px;
  padding: 24px;
  box-shadow: 0 4px 24px rgba(0,0,0,0.3);
}
.stat-section-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid rgba(255,255,255,0.06);
}
.section-icon { font-size: 24px; }
.stat-section-header h3 {
  font-size: 18px;
  font-weight: 700;
  color: #f1f3f5;
}
.chart-wrapper {
  min-height: 400px;
}
</style>
