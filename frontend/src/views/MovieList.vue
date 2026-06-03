<template>
  <div class="movie-list-page">
    <div class="page-header">
      <button class="back-btn" @click="$router.push('/home')">← 返回首页</button>
      <h2>电影列表</h2>
    </div>
    <div class="movie-table-container">
      <table class="movie-table">
        <thead>
          <tr>
            <th>电影名称</th>
            <th>评分</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="movie in movies" :key="movie.id">
            <td>{{ movie.title }}</td>
            <td class="score-cell">{{ movie.score || '暂无' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import request from '../api/request'

const movies = ref([])

onMounted(async () => {
  const res = await request.get('/movies')
  movies.value = res.data.data
})
</script>

<style scoped>
.movie-list-page {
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
.movie-table-container {
  background: linear-gradient(145deg,#1a1f2e,#131826);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 4px 24px rgba(0,0,0,0.3);
}
.movie-table {
  width: 100%;
  border-collapse: collapse;
}
.movie-table th {
  background: #1e2438;
  color: #9ca3af;
  font-weight: 600;
  font-size: 13px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  padding: 14px 20px;
  text-align: left;
  border-bottom: 1px solid rgba(255,255,255,0.06);
}
.movie-table td {
  padding: 12px 20px;
  color: #f1f3f5;
  font-size: 14px;
  border-bottom: 1px solid rgba(255,255,255,0.03);
}
.movie-table tbody tr:hover {
  background: rgba(99,102,241,0.05);
}
.score-cell {
  color: #f59e0b;
  font-weight: 600;
}
</style>
