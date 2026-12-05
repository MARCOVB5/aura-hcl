<template>
  <Line
    id="ecg-chart"
    :options="chartOptions"
    :data="chartData"
  />
</template>

<script setup>
import { Line } from 'vue-chartjs'
import {
  Chart as ChartJS, Title, Tooltip, Legend, LineElement, CategoryScale, LinearScale, Filler, PointElement
} from 'chart.js'

ChartJS.register(CategoryScale,
 LinearScale,
 PointElement,
 LineElement,
 Title,
 Tooltip,
 Legend,
 Filler)

const props = defineProps({
  ecgData: Object
})

console.log("ecgdata : ")
console.log(props.ecgData)

const chartData = {
  labels: props.ecgData.date,
  datasets: [{
    data: props.ecgData.data
  }]
}

const chartOptions = {
  responsive: true,
  pointRadius: 0,
  plugins: {
    legend: {
      display: false,
    },
    title: {
      text: 'Electrocardiogramme',
    },
  }
}

</script>
