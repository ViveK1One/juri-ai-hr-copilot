import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1"
});

function authHeaders() {
  const token = localStorage.getItem("token");
  return token ? { Authorization: `Bearer ${token}` } : {};
}

export function isAuthenticated(): boolean {
  return Boolean(localStorage.getItem("token"));
}

export async function login(email: string, password: string) {
  const { data } = await api.post("/auth/login", { email, password });
  localStorage.setItem("token", data.access_token);
  return data;
}

export async function askAssistant(question: string, context = "") {
  const { data } = await api.post(
    "/assistant/ask",
    { question, context },
    { headers: authHeaders() }
  );
  return data;
}

export async function analyzeWorkflow(workflow_text: string) {
  const { data } = await api.post(
    "/workflows/analyze",
    { workflow_text },
    { headers: authHeaders() }
  );
  return data;
}

export async function generatePlaybook(workflow_text: string) {
  const { data } = await api.post(
    "/playbook/generate",
    { workflow_text },
    { headers: authHeaders() }
  );
  return data;
}

export async function getDashboardMetrics() {
  const { data } = await api.get("/dashboard/metrics", { headers: authHeaders() });
  return data;
}

export function formatApiError(error: unknown): string {
  if (!axios.isAxiosError(error)) {
    return "Request failed. Please try again.";
  }
  const detail = error.response?.data?.detail;
  if (typeof detail === "string") {
    return detail;
  }
  if (Array.isArray(detail)) {
    return detail.map((d) => d.msg ?? JSON.stringify(d)).join("; ");
  }
  return error.message || "Request failed.";
}
