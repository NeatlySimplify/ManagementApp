<script setup>
  import { ref, defineProps, defineModel } from 'vue'

  const isReadOnly = defineProps('isReadOnly', { type: Boolean })

  const notes = defineModel('notes', { type: Object })

  const notesPlaceholder = ref({
    key: '',
    text: '',
  })
  const editNoteFlag = ref(false)
  const oldNoteKey = ref('')

  function cleanNotePlaceholder() {
    notesPlaceholder.value.key = ''
    notesPlaceholder.value.text = ''
    editNoteFlag.value = false
    oldNoteKey.value = ''
  }
  function insertNote() {
    const key = notesPlaceholder.value.key.trim()
    const text = notesPlaceholder.value.text.trim()

    if (!key || !text) return

    notes.value[key] = text

    cleanNotePlaceholder()
  }
  function deleteNote(key) {
    delete notes.value[key]
  }
  function editNote() {
    deleteNote(oldNoteKey.value)
    insertNote()
    cleanNotePlaceholder()
  }
  function takeNote(text, key) {
    notesPlaceholder.value.key = key
    notesPlaceholder.value.text = text
    editNoteFlag.value = true
    oldNoteKey.value = key
  }
</script>
<template>
  <div class="">
    <h5>Notas:</h5>
    <div v-if="isReadOnly">
      <div class="input-group my-3">
        <span class="input-group-text">Título</span>
        <input
          v-model="notesPlaceholder.key"
          type="text"
          class="form-control"
          maxlength="40"
        />
      </div>
      <div class="input-group">
        <span class="input-group-text">Nota:</span>
        <textarea
          v-model="notesPlaceholder.text"
          class="form-control"
        />
      </div>
      <div class="my-2">
        <button
          v-if="!editNoteFlag"
          class="btn btn-outline-primary p-1"
          @click="insertNote()"
        >
          Salvar
        </button>
        <button
          v-else
          class="btn btn-outline-primary p-1"
          @click="editNote()"
        >
          Salvar
        </button>
      </div>
    </div>
    <div class="border rounded">
      <ul class="list-group list-group">
        <li
          v-for="(text, key) in notes"
          :key="key"
          class="list-group-item"
        >
          <div class="ms-2 me-auto">
            <div class="fw-bold">
              <span
                v-if="isReadOnly"
                class="btn-close btn-danger me-5"
                @click="deleteNote(key)"
              ></span
              >{{ key }}
              <hr />
            </div>
            <p>{{ text }}</p>
            <hr />
            <button
              v-if="isReadOnly"
              class="btn btn-outline-secondary"
              @click="takeNote(text, key)"
            >
              Editar Nota
            </button>
          </div>
        </li>
      </ul>
    </div>
  </div>
</template>
