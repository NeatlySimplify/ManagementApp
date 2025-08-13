<script setup>
  import { defineModel, defineProps } from 'vue'

  const prop = defineProps({
    title: {
      type: [String, null],
      required: false,
      default: null,
    },
    isReadOnly: {
      type: Boolean,
      required: false,
      default: false,
    },
    type: {
      type: String,
      required: false,
      default: 'text',
    },
    required: {
      type: Boolean,
      required: false,
      default: false,
    },
  })

  const placeholder = defineModel('placeholder')
</script>
<template>
  <div class="my-3 row rounded shadow-sm">
    <label
      for="data"
      class="col-3 form-label"
      >{{ prop.title }}</label
    >
    <div class="col-9">
      <input
        id="data"
        v-model="placeholder"
        :type="prop.type"
        :readonly="prop.isReadOnly"
        :required="required"
        class="form-control"
      />
    </div>
  </div>
</template>
