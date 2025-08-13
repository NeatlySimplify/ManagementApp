<script setup>
  import { RouterView, useRoute } from 'vue-router'
  import SidebarComponent from '@/features/common/SidebarComponent.vue'
  import { watch, ref } from 'vue'

  const route = useRoute()
  const notAllowedList = ['root', 'register', 'first-access']

  const shouldLoadSidebar = ref(false)

  watch(
    () => route.name,
    ((name) => {
      shouldLoadSidebar.value = !notAllowedList.includes(name)
    },
    { immediate: true })
  )
</script>

<template>
  <SidebarComponent v-if="shouldLoadSidebar" />
  <div class="container my-5">
    <RouterView />
  </div>
</template>
