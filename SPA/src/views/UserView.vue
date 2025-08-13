<script setup>
  import { ref } from 'vue'
  import BankAccountTableComponent from '@/features/common/BankAccountTableComponent.vue'
  import PerfilComponent from '@/features/user/PerfilComponent.vue'
  import SettingsComponent from '@/features/user/SettingsComponent.vue'

  const view_component = ref('perfil')
</script>
<template>
  <div class="container">
    <div
      class="btn-group"
      role="group"
      aria-label="Basic radio toggle button group"
    >
      <input
        id="btnradio1"
        v-mode="view_component"
        type="radio"
        class="btn-check"
        name="btnradio"
        value="perfil"
        autocomplete="off"
      />
      <label
        class="btn btn-outline-primary"
        for="btnradio1"
        >Perfil</label
      >

      <input
        id="btnradio2"
        v-mode="view_component"
        type="radio"
        class="btn-check"
        name="btnradio"
        value="settings"
        autocomplete="off"
        @click="userComponent('settings')"
      />
      <label
        class="btn btn-outline-primary"
        for="btnradio2"
        >Customização</label
      >

      <input
        id="btnradio3"
        v-mode="view_component"
        type="radio"
        class="btn-check"
        name="btnradio"
        value="bank_account"
        autocomplete="off"
        @click="userComponent('bank_account')"
      />
      <label
        class="btn btn-outline-primary"
        for="btnradio3"
        >Contas Bancárias</label
      >
    </div>
    <div v-if="view_component === 'bank_acocunt'">
      <BankAccountTableComponent />
    </div>
    <div v-if="view_component === 'settings'">
      <SettingsComponent />
    </div>
    <div v-else>
      <PerfilComponent />
    </div>
  </div>
</template>
