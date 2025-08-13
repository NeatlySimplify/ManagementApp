<script setup>
  import { ref } from 'vue'
  import BareModal from '@/features/common/BareModal.vue'
  import SettingsComponent from '@/features/user/SettingsComponent.vue'
  import BankAccountForm from '@/features/user/BankAccountForm.vue'
  import { useRouter } from 'vue-router'
  import { useUserStore } from '@/features/user/store'

  const step = ref(true)
  const mode = 'create'
  const router = useRouter()
  const userStore = useUserStore()

  function closeModal() {
    step.value = !step.value
  }

  function finished() {
    userStore.fetchData()
    router.push({ name: 'board' })
  }
</script>

<template>
  <BareModal
    v-if="step"
    title=""
    @close="closeModal"
  >
    <BankAccountForm
      :mode="mode"
      @close="closeModal"
    />
  </BareModal>
  <SettingsComponent
    v-if="!step"
    :mode="mode"
    @finished="finished"
  ></SettingsComponent>
</template>
