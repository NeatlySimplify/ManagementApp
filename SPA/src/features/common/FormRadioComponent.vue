<script setup>
  import { defineModel, defineProps } from 'vue'

  const prop = defineProps({
    title: {
      type: String,
      required: true,
    },
    isReadOnly: {
      type: Boolean,
      required: true,
    },
  })

  const placeholder = defineModel('placeholder', { type: Boolean, default: false })
</script>
<template>
  <p class="form-label">
    {{ prop.title }}
  </p>
  <div
    class="btn-group my-3 col-12"
    role="group"
  >
    <input
      id="btnradio1"
      v-model="placeholder"
      type="radio"
      :readonly="isReadOnly"
      class="btn-check col-6"
      name="btnradio"
      value="true"
    />
    <label
      class="btn btn-outline-primary"
      for="btnradio1"
      >Efetivo</label
    >

    <input
      id="btnradio2"
      v-model="placeholder"
      type="radio"
      :readonly="isReadOnly"
      class="btn-check col-6"
      name="btnradio"
      value="false"
    />
    <label
      class="btn btn-outline-secondary"
      for="btnradio2"
      >Não Efetivado</label
    >
  </div>
</template>
