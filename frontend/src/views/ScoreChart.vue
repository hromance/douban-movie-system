<template>
  <div ref="chart" style="height:500px;width:100%;"></div>
</template>

<script setup>
import * as echarts from 'echarts'
import { onMounted, ref } from 'vue'
import { getScore } from '../api/statistics'

const chart = ref()

onMounted(async () => {
  const res = await getScore()
  const data = res.data.data || {}
  const names = Object.keys(data)
  const values = Object.values(data)

  const myChart = echarts.init(chart.value)

  myChart.setOption({
    tooltip: {
      trigger: 'axis',
      backgroundColor: '#1e2438',
      borderColor: 'rgba(255,255,255,0.06)',
      borderWidth: 1,
      textStyle: { color: '#f1f3f5' }
    },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: {
      type: 'category',
      data: names,
      axisLabel: { color: '#6b7280' },
      axisLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } }
    },
    yAxis: {
      type: 'value',
      axisLabel: { color: '#6b7280' },
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.05)' } }
    },
    series: [{
      type: 'bar',
      data: values,
      itemStyle: {
        borderRadius: [4,4,0,0],
        color: new echarts.graphic.LinearGradient(0,0,0,1,[
          { offset:0, color:'#6366f1' },
          { offset:1, color:'#a855f7' }
        ])
      },
      barMaxWidth: 40
    }]
  })
})
</script>
