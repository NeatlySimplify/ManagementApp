<script setup>
  import { useUserStore } from '@/features/user/store'
  import { defineProps, onBeforeMount, ref, defineEmits } from 'vue'
  import NotesComponent from '@/features/common/NotesComponent.vue'
  import FormInputComponent from '@/features/common/FormInputComponent.vue'
  import FormSelectComponent from '@/features/common/FormSelectComponent.vue'
  import FormRadioComponent from '@/features/common/FormRadioComponent.vue'
  import FormNumberComponent from '@/features/common/FormNumberComponent.vue'

  onBeforeMount(() => {
    if (props.mode === 'show' && props.id !== null) {
      account.value = { ...userStore.getBankAccount(props.id) }
    }
  })

  const emit = defineEmits(['close'])

  const props = defineProps({
    id: {
      type: [String, null],
      required: false,
      default: null,
    },
    mode: {
      type: String,
      default: 'show',
    },
  })
  const userStore = useUserStore()
  const settings = userStore.getSettings
  const isReadOnly = ref(false)
  const account = ref({
    bank_name: '',
    account_name: '',
    type_tag: '',
    balance: 0,
    notes: {},
  })

  function changeMode() {
    isReadOnly.value = !isReadOnly.value
  }

  async function handlerUpdate() {
    await submitForm()
    changeMode()
  }

  function close() {
    emit('close')
  }

  function deleteAccount() {
    userStore.removeBankAccount(account.value.id)
    close()
  }
  async function submitForm() {
    if (props.mode === 'create') {
      userStore.createBankAccount(account.value)
    } else {
      userStore.updateBankAccount(account.value)
    }
  }
</script>

<template>
  <div class="modal-header">
    <h5 class="modal-title">
      {{ account.account_name }}
    </h5>
  </div>
  <div class="modal-body">
    <div>
      <form @submit.prevent>
        <FormInputComponent
          v-model:placeholder="account.account_name"
          title="Nome da Conta"
          :required="true"
          :isReadOnly="isReadOnly"
        />

        <FormInputComponent
          v-model:placeholder="account.bank_name"
          title="Nome do Banco"
          :required="true"
          :isReadOnly="isReadOnly"
        />

        <FormRadioComponent
          v-model:placeholder="account.ignore_on_totals"
          title="Esta Ativo ou Arquivado?"
          :isReadOnly="isReadOnly"
          :required="true"
        />

        <FormSelectComponent
          v-if="userStore.first_access ? false : true"
          v-model:placeholder="account.type_tag"
          :types="settings.account_types"
          title="Tipos de Contas Bancárias"
        ></FormSelectComponent>

        <FormNumberComponent
          v-if="userStore.first_access ? true : false"
          v-model:placeholder="account.balance"
          title="Balanço"
          :isReadOnly="isReadOnly"
        ></FormNumberComponent>
        <FormNumberComponent
          v-else
          v-model:placeholder="account.balance"
          title="Balanço"
          :isReadOnly="true"
        ></FormNumberComponent>

        <NotesComponent
          v-model:notes="account.notes"
          :isReadOnly="isReadOnly"
        />
        <div class="my-3 d-flex justify-content-between">
          <button
            :disabled="!isReadOnly"
            type="button"
            class="btn btn-warning"
            @click="changeMode"
          >
            Editar
          </button>
          <button
            :disabled="isReadOnly"
            type="submit"
            class="btn btn-primary"
            @click="handlerUpdate"
          >
            Salvar
          </button>
          <button
            type="button"
            class="btn btn-danger"
            v-if="!userStore.first_access"
            @click="deleteAccount"
          >
            Excluir
          </button>
        </div>
      </form>
    </div>
  </div>
  <div class="modal-footer">
    <button
      type="button"
      class="btn btn-primary"
      @click="close"
    >
      Fechar Formulário
    </button>
  </div>
</template>
