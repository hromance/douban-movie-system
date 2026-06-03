<template>
  <div ref="chart" style="height:600px;width:100%;"></div>
</template>

<script setup>
import * as echarts from 'echarts'
import { onMounted, ref } from 'vue'
import { getYear } from '../api/statistics'

const chart = ref()

onMounted(async () => {
  const res = await getYear()
  const names = Object.keys(res.data.data || {})
  const values = Object.values(res.data.data || {})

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
      data: names,
      axisLabel: { color: '#6b7280', rotate: 45 },
      axisLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } }
    },
    yAxis: {
      type: 'value',
      axisLabel: { color: '#6b7280' },
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.05)' } }
    },
    series: [{
      type: 'line',
      smooth: true,
      data: values,
      lineStyle: { color: '#6366f1', width: 3 },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0,0,0,1,[
          { offset:0, color:'rgba(99,102,241,0.3)' },
          { offset:1, color:'rgba(99,102,241,0.02)' }
        ])
      },
      itemStyle: { color: '#6366f1' },
      symbol: 'circle',
      symbolSize: 6
    }]
  })
})
</script>
