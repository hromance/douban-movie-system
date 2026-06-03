<template>
  <div ref="chart" style="height:600px;width:100%;"></div>
</template>

<script setup>
import * as echarts from 'echarts'
import { onMounted, ref } from 'vue'
import { getRegion } from '../api/statistics'

const chart = ref()

onMounted(async () => {
  const res = await getRegion()
  const data = []
  for (const key in (res.data.data || {})) {
    data.push({ name: key, value: res.data.data[key] })
  }

  const myChart = echarts.init(chart.value)

  myChart.setOption({
    tooltip: {
      trigger: 'item',
      backgroundColor: '#1e2438',
      borderColor: 'rgba(255,255,255,0.06)',
      borderWidth: 1,
      textStyle: { color: '#f1f3f5' },
      formatter: '{b}: {c} ({d}%)'
    },
    series: [{
      type: 'pie',
      radius: ['30%', '65%'],
      center: ['50%', '50%'],
      avoidLabelOverlap: false,
      itemStyle: {
        borderRadius: 6,
        borderColor: '#1a1f2e',
        borderWidth: 3
      },
      label: {
        color: '#9ca3af',
        fontSize: 13
      },
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0,0,0,0.5)'
        }
      },
      data: data
    }]
  })
})
</script>
