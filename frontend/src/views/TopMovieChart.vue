<template>
  <div ref="chart" style="height:700px;width:100%;"></div>
</template>

<script setup>
import * as echarts from 'echarts'
import { onMounted, ref } from 'vue'
import { getTop } from '../api/statistics'

const chart = ref()

onMounted(async () => {
  const res = await getTop()
  const names = []
  const scores = []
  ;(res.data.data || []).forEach(item => {
    names.push(item.title)
    scores.push(item.score)
  })

  const myChart = echarts.init(chart.value)

  myChart.setOption({
    tooltip: {
      trigger: 'axis',
      backgroundColor: '#1e2438',
      borderColor: 'rgba(255,255,255,0.06)',
      borderWidth: 1,
      textStyle: { color: '#f1f3f5' }
    },
    grid: { left: '3%', right: '8%', bottom: '3%', containLabel: true },
    xAxis: {
      type: 'value',
      axisLabel: { color: '#6b7280' },
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.05)' } }
    },
    yAxis: {
      type: 'category',
      data: names,
      axisLabel: { color: '#9ca3af', fontSize: 11 },
      axisLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } }
    },
    series: [{
      type: 'bar',
      data: scores.map((v, i) => ({
        value: v,
        itemStyle: {
          color: new echarts.graphic.LinearGradient(0,0,1,0,[
            { offset: 0, color: i < 3 ? '#a855f7' : '#6366f1' },
            { offset: 1, color: i < 3 ? '#6366f1' : '#818cf8' }
          ]),
          borderRadius: [0, 6, 6, 0]
        }
      })),
      barMaxWidth: 28
    }]
  })
})
</script>
