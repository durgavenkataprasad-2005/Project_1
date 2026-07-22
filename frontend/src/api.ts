import axios from 'axios';

export const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/api' });
export type ApiStatus = { status: string; service: string; ai_mode: string };
export async function getApiStatus(): Promise<ApiStatus> { const { data } = await api.get<ApiStatus>('/health'); return data; }
