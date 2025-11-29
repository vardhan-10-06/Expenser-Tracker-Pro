import axios from "axios";
const API_URL = "http://127.0.0.1:8000";

export const getTransactions = () => axios.get(`${API_URL}/transactions`);
export const addTransaction = (data) => axios.post(`${API_URL}/transactions`, data);
export const deleteTransaction = (id) => axios.delete(`${API_URL}/transactions/${id}`);
export const uploadFile = (formData) => axios.post(`${API_URL}/upload`, formData, { headers: { 'Content-Type': 'multipart/form-data' } });
