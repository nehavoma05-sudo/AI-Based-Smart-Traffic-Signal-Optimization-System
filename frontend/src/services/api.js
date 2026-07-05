const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "/api";

const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function request(path, options = {}, retries = 1) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  }).catch(async (error) => {
    if (retries > 0) {
      await delay(600);
      return request(path, options, retries - 1);
    }
    throw new Error(`Backend unavailable: ${error.message}`);
  });

  if (!response.ok) {
    let detail = `Request failed with ${response.status}`;
    try {
      const body = await response.json();
      detail = body.detail || body.message || detail;
    } catch {
      // Keep the generic message if the backend did not send JSON.
    }
    throw new Error(detail);
  }

  return response.json();
}

export const api = {
  health: () => request("/"),
  generateSnapshots: () => request("/snapshots/generate", { method: "POST" }),
  analyzeSnapshots: () => request("/snapshots/analyze", { method: "POST" }),
  latestTraffic: () => request("/traffic/latest"),
  dashboard: () => request("/dashboard/live"),
  runNextCycle: () => request("/signal/next-cycle", { method: "POST" }),
  startController: () => request("/signal/start", { method: "POST" }),
  stopController: () => request("/signal/stop", { method: "POST" }),
  signalStatus: () => request("/signal/status"),
};
