import axios from "axios";

const api = axios.create({
  //baseURL: window.__API_URL__, // On Production, reads the api from the index received
  baseURL: 'http://localhost:8000',
  timeout: 10000,
  withCredentials: true,
});

export default api;
