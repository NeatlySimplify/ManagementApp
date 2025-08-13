<script setup>
  import { defineModel, ref } from 'vue'
  import { useUserStore } from '@/features/user/store'
  import BareModal from '@/features/common/BareModal.vue'
  import BankAccountForm from '@/features/user/BankAccountForm.vue'

  const userStore = useUserStore()
  const setting = userStore.getSettings
  const isModalOpen = ref(false)
  const mode = ref('')
  const account_id = ref(null)

  function deleteAccount(item) {
    if (setting.default_bank_account === item.id) {
      alert('Não é possívle deletar a conta bancária padrão!')
    } else {
      userStore.removeBankAccount(item.id)
    }
  }

  function closeModal() {
    isModalOpen.value = false
  }

  function createRecord() {
    isModalOpen.value = true
    mode.value = 'create'
  }

  function getAccount(item) {
    mode.value = 'show'
    account_id.value = item.id
    isModalOpen.value = true
  }

  const accounts = defineModel('accounts', { type: Array })
</script>

<template>
  <div class="flex items-center justify-between mb-5">
    <h2 class="fs-3">Contas Bancárias</h2>
    <button
      class="btn btn-outline-secondary d-grid gap-2"
      @click="createRecord()"
    >
      <span>&#10133;</span> Adicionar nova Conta
    </button>
  </div>
  <table class="table table-hover">
    <thead>
      <tr>
        <th scope="col">Nome da Conta</th>
        <th scope="col">Balanço</th>
        <th scope="col">Ignorar nos Totais</th>
        <th scope="col">#</th>
      </tr>
    </thead>
    <tbody class="table-group-divider">
      <tr
        v-for="(item, index) in accounts"
        :key="index"
      >
        <td>{{ item.bank_account }}</td>
        <td>{{ item.balance }}</td>
        <td>{{ item.ignore_on_totals }}</td>
        <td>
          <div class="dropdown">
            <button
              class="btn btn-outline-secondary dropdown-toggle"
              type="button"
              data-bs-toggle="dropdown"
              aria-expanded="false"
            />
            <ul class="dropdown-menu">
              <li>
                <a
                  class="dropdown-item"
                  href="#"
                  @click="getAccount(item)"
                  >Ver Mais!</a
                >
              </li>
              <li>
                <a
                  class="dropdown-item"
                  href="#"
                  @click="deleteAccount(item)"
                  >Excluir!</a
                >
              </li>
            </ul>
          </div>
        </td>
      </tr>
    </tbody>
  </table>
  <BareModal
    v-if="isModalOpen"
    :title="name"
    @close="closeModal"
  >
    <BankAccountForm
      :id="account_id"
      :mode="mode"
      @close="closeModal"
    />
  </BareModal>
</template>
