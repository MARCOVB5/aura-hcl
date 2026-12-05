// in the global monitoring only some vital signs are shown :
// ECG (courbe D2)
// SpO2
// pression artérielle (invasive ou non invasive): courbe quand invasive
// ETCO2 si le patient est intubé
<script setup>
import ECGChart from '@/components/ECGChart.vue';

const ecgData = { date: [5, 7, 9, 11, 13, 15, 17], data: [5, 7, 3, 11, 9, 15, 5] };

</script>

<template>
  <header class="page-header">
    <div class="heading">
      <h2 class="service-name">Service de réanimation</h2>
    </div>
    <div class="title-row">
      <div>
        <h1 class="page-title">Service de monitoring global</h1>
      </div>
    </div>
  </header>

  <div class="page-content">
    <div>
      <p class="vital-sign-label">Diagramme d'ECG:</p>
      <ECGChart class="vital-sign-value" :ecgData="ecgData"/>
    </div>
    <div>
      <p class="vital-sign-label"> SPO2 : </p>
      <p class="vital-sign-value"> 90% </p>
    </div>
  </div>
</template>

<style scoped>
.vital-sign-label {
  height: 36px;
  padding: 0 12px;
  font-weight: 500;
}
.vital-sign-value {
  height: 30px;
  padding: 0 12px;
  font-weight: 500;
}
</style>
