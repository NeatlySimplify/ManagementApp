<script setup>
  import { useRouter, RouterLink } from 'vue-router'
  import { ref } from 'vue'
  import api from '@/util/api'
  import { useUserStore } from '@/features/user/store'
  import FormInputComponent from '@/features/common/FormInputComponent.vue'
  import PasswordComponent from '@/features/common/PasswordComponent.vue'

  const userStore = useUserStore()
  const router = useRouter()
  const data = ref({
    email: '',
    password: '',
  })

  const isLoading = ref(false)
  const valid = ref(false)

  const onSubmit = async () => {
    try {
      const request = await api.post('/api/auth/login', data.value)

      if (request.status === 200) {
        userStore.first_access = request.data.first_access
        if (userStore.first_access) {
          userStore.auth = true
          router.push({ name: 'first_access' })
          console.log('Ainda estou aqui')
        } else {
          userStore.fetchData()
          router.push({ name: 'board' })
        }
      }
    } catch (err) {
      if (err.response.status === 401) {
        alert('Usuário ou senha incorreta')
      } else {
        console.error('Erro desconhecido:', err.message)
      }
    }
  }
</script>

<template>
  <div class="container-fluid border rounded border-top-0">
    <form @submit.prevent="onSubmit">
      <FormInputComponent
        v-model:placeholder="data.email"
        title="E-mail:"
        :required="true"
        :isReadOnly="false"
      />
      <PasswordComponent
        v-model:passwordModel="data.password"
        v-model:valid="valid"
        label="Senha"
      />
      <div class="mb-3 row">
        <div class="btn-group d-flex">
          <RouterLink
            class="btn btn-outline-danger btn-lg flex-grow-1"
            :to="{ name: 'register' }"
            :class="{ disabled: isLoading }"
          >
            Registrar
          </RouterLink>
          <button
            type="submit"
            :disabled="!valid"
            class="btn btn-outline-primary btn-lg flex-grow-1"
          >
            Login
            <i
              v-if="isLoading"
              class="fa fa-spinner fa-spin"
            />
          </button>
        </div>
      </div>
    </form>
  </div>
</template>
