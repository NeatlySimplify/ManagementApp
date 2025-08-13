<script setup>
  import { defineProps, defineModel, ref } from 'vue'

  const selectedOptions = defineModel('selectedOptions', { type: Array })
  const props = defineProps({
    title: { type: [String, null], required: false, default: null },
  })

  const input_value = ref('')

  function add() {
    const new_value = input_value.value.trim()

    // Prevent duplicates by checking if id already selected
    if (!selectedOptions.value.includes(new_value)) {
      selectedOptions.value.push(new_value)
    }
    input_value.value = '' // reset input
  }

  function remove(index) {
    selectedOptions.value.splice(index, 1)
  }
</script>

<template>
  <div class="my-3 row">
    <div class="col-3">
      <label
        v-if="props.title"
        for="exampleDataList"
        class="form-label"
        >{{ props.title }}</label
      >
    </div>
    <div class="col-9">
      <span
        v-for="(item, index) in selectedOptions"
        :key="index"
        class="bg-secondary rounded btn-sm me-2"
      >
        {{ item }}
        <button
          type="button"
          class="btn-close m-1"
          @click="remove(index)"
        ></button>
      </span>

      <input
        id="exampleDataList"
        v-model="input_value"
        class="form-control mt-2"
        list="datalistOptions"
        placeholder="Type and press enter or select"
        @keydown.enter.prevent="add"
      />
    </div>

    <datalist id="datalistOptions">
      <option
        v-for="(item, index) in selectedOptions"
        :key="index"
        :value="item"
      >
        {{ item }}
      </option>
    </datalist>
  </div>
</template>
