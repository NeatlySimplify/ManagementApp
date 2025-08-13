<script setup>
  import { ref, defineProps, onMounted, defineEmits } from 'vue'
  import { useUserStore } from '@/features/user/store'
  import FormSelectMultipleComponent from '@/features/common/FormSelectMultipleComponent.vue'
  import FormInputComponent from '@/features/common/FormInputComponent.vue'

  const props = defineProps({
    mode: {
      type: String,
      default: 'show',
    },
  })

  const emit = defineEmits(['finished'])
  onMounted(() => {
    if (props.mode === 'show') {
      settings.value = { ...userStore.getSettings }
    } else {
      changeMode()
    }
  })

  const userStore = useUserStore()
  const settings = ref({})
  const isReadOnly = ref(true)

  function changeMode() {
    isReadOnly.value = !isReadOnly.value
  }

  function handlerUpdate() {
    changeMode()
    submitForm()
  }

  function submitForm() {
    if (props.mode === 'show') {
      userStore.updateSettings(settings.value)
    } else {
      userStore.createSettings(settings.value)
      emit('finished')
    }
  }
</script>
<template>
  <form
    @submit.prevent
    class="container"
  >
    <div class="row justify-content-center">
      <p class="fs-3">Personalização</p>
      <div class="border rounded col-10 my-3">
        <p class="fs-4">Movement:</p>
        <p class="fs-5">
          Esta palavra "Movement" representa uma movimentação financeira genérica, você pode mudar o
          nome para "Entrada", "Conta", ou qualquer outra coisa que faça sentido para seu uso
          diário.
        </p>
      </div>
      <FormInputComponent
        title="Movement:"
        v-model:placeholder="settings.movement_title"
        :isReadOnly="isReadOnly"
        :required="true"
        class="col-10 ms-1"
      ></FormInputComponent>

      <div class="border rounded col-10 my-3">
        <p class="fs-4">Record:</p>
        <p class="fs-5">
          Esta palavra "Record" representa uma "Ação" ou "Registro" ou "Serviço", você pode mudar o
          nome para qualquer outra coisa que faça sentido para seu uso diário.
        </p>
      </div>
      <FormInputComponent
        v-model:placeholder="settings.record_title"
        :isReadOnly="isReadOnly"
        :required="true"
        class="col-10 ms-1"
        title="Record"
      ></FormInputComponent>

      <div class="border rounded col-10 my-3">
        <p class="fs-4">Entity:</p>
        <p class="fs-5">
          Esta palavra "Entity" representa uma "Entidade" genérica, podendo ser um "Cliente",
          "Organização", "Sócio" você pode mudar o nome para qualquer outra coisa que faça sentido
          para seu uso diário.
        </p>
      </div>
      <FormInputComponent
        v-model:placeholder="settings.entity_title"
        :isReadOnly="isReadOnly"
        :required="true"
        title="Entity"
        class="col-10 ms-1"
      ></FormInputComponent>
      <div
        v-if="mode === 'show'"
        class="row my-3"
      >
        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.entity_types"
          :title="'Tipos de ' + settings.entity_title"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.entity_document_types"
          title="Tipos de Documentos"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.account_types"
          title="Tipos de Conta Bancária"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.contact_number_types"
          title="Tipos de Numero de Contato"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.record_types"
          :title="'Tipos de ' + settings.record_title"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.record_status"
          :title="'Tipos de Status de ' + settings.record_title"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.movement_income_types"
          :title="'Categorias de Entrada - ' + settings.movement_title"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.movement_expense_types"
          :title="'Categorias de Saída - ' + settings.movement_title"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.scheduler_types"
          title="Tipos de Evento"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.relationship_status"
          title="Tipos de Relações Cíveis"
        ></FormSelectMultipleComponent>

        <FormSelectMultipleComponent
          v-mode:selectedOptions="settings.sex"
          title="Tipos de Sexo"
        ></FormSelectMultipleComponent>
      </div>
    </div>
    <div class="m-5 d-flex justify-content-between">
      <button
        type="button"
        class="btn btn-secondary"
        @click="changeMode"
      >
        Editar
      </button>
      <button
        type="submit"
        class="btn btn-secondary"
        @click="handlerUpdate"
      >
        Salvar
      </button>
    </div>
  </form>
</template>
