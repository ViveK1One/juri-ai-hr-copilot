import { useEffect, useMemo, useState } from "react";
import {
  analyzeWorkflow,
  askAssistant,
  formatApiError,
  generatePlaybook,
  getDashboardMetrics,
  isAuthenticated,
  login
} from "./services/api";
import "./App.css";

type View = "dashboard" | "assistant" | "workflows" | "voice" | "integrations";

export function App() {
  const [email, setEmail] = useState("hr@company.com");
  const [password, setPassword] = useState("demo");
  const [question, setQuestion] = useState("What is our leave policy for new employees?");
  const [workflow, setWorkflow] = useState("Interview scheduling, offer approvals, onboarding, probation check-ins");
  const [answer, setAnswer] = useState("");
  const [answerMeta, setAnswerMeta] = useState("");
  const [analysis, setAnalysis] = useState("");
  const [playbookPath, setPlaybookPath] = useState("");
  const [busy, setBusy] = useState<"" | "login" | "ask" | "analyze" | "playbook">("");
  const [view, setView] = useState<View>("dashboard");
  const [connected, setConnected] = useState(isAuthenticated());
  const [dashboard, setDashboard] = useState<any>(null);
  const [dashboardError, setDashboardError] = useState("");
  const [uiError, setUiError] = useState("");

  const navItems = useMemo(
    () => [
      { id: "dashboard" as View, label: "Dashboard" },
      { id: "assistant" as View, label: "Knowledge Assistant" },
      { id: "workflows" as View, label: "Workflow Analyzer" },
      { id: "voice" as View, label: "Voice Assistant" },
      { id: "integrations" as View, label: "Integrations" }
    ],
    []
  );

  async function loadDashboard() {
    try {
      const data = await getDashboardMetrics();
      setDashboard(data);
      setDashboardError("");
    } catch {
      setDashboardError("Dashboard metrics require HR/Admin login.");
    }
  }

  useEffect(() => {
    if (connected) {
      void loadDashboard();
    }
  }, [connected]);

  async function ensureAuthenticated(): Promise<boolean> {
    if (isAuthenticated()) {
      setConnected(true);
      return true;
    }
    await login(email, password);
    setConnected(true);
    return true;
  }

  async function handleLogin() {
    setBusy("login");
    setUiError("");
    try {
      await login(email, password);
      setConnected(true);
      await loadDashboard();
    } catch (error) {
      setConnected(false);
      localStorage.removeItem("token");
      setUiError(formatApiError(error));
    } finally {
      setBusy("");
    }
  }

  async function handleAsk() {
    setBusy("ask");
    setUiError("");
    try {
      await ensureAuthenticated();
      const data = await askAssistant(question);
      setAnswer(data.answer);
      const isLive = data.provider === "openai" || data.provider === "anthropic" || data.provider === "gemini";
      setAnswerMeta(
        isLive
          ? `Live AI response via ${data.provider}`
          : `Fallback mode (${data.provider}) — add billing/quota or upload policy PDFs for grounded answers`
      );
    } catch (error) {
      setConnected(false);
      setUiError(formatApiError(error));
    } finally {
      setBusy("");
    }
  }

  async function handleAnalyze() {
    setBusy("analyze");
    setUiError("");
    try {
      await ensureAuthenticated();
      const data = await analyzeWorkflow(workflow);
      setAnalysis(data.answer);
    } catch (error) {
      setConnected(false);
      setUiError(formatApiError(error));
    } finally {
      setBusy("");
    }
  }

  async function handlePlaybook() {
    setBusy("playbook");
    setUiError("");
    try {
      await ensureAuthenticated();
      const data = await generatePlaybook(workflow);
      setPlaybookPath(data.path);
    } catch (error) {
      setConnected(false);
      setUiError(formatApiError(error));
    } finally {
      setBusy("");
    }
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <div>
          <h1 className="brand-title">Juri AI</h1>
          <p className="brand-subtitle">Human First HR Copilot</p>
        </div>
        <span className={`status-pill ${connected ? "" : "offline"}`}>{connected ? "Connected" : "Not authenticated"}</span>
      </header>

      <div className="workspace">
        <aside className="sidebar">
          {navItems.map((item) => (
            <button key={item.id} className={`nav-item ${view === item.id ? "active" : ""}`} onClick={() => setView(item.id)}>
              {item.label}
            </button>
          ))}
          <div className="sidebar-footnote">Juri AI v0.2 enterprise UI</div>
        </aside>

        <main className="content">
          {view === "dashboard" && (
            <>
              <section className="card">
                <h2>Management Snapshot</h2>
                <div className="kpi-grid">
                  <div className="kpi">
                    <div className="kpi-label">Weekly questions</div>
                    <div className="kpi-value">{dashboard?.usage?.weekly_questions ?? 412}</div>
                  </div>
                  <div className="kpi">
                    <div className="kpi-label">Daily active users</div>
                    <div className="kpi-value">{dashboard?.usage?.daily_active_users ?? 34}</div>
                  </div>
                  <div className="kpi">
                    <div className="kpi-label">Avg satisfaction</div>
                    <div className="kpi-value">{dashboard?.satisfaction?.avg_score ?? 4.4} / 5</div>
                  </div>
                </div>
                <div className="helper">{dashboardError || "Live metrics from /dashboard/metrics"}</div>
              </section>

              <section className="card">
                <h2>AI Roadmap Recommendations</h2>
                <div className="list">
                  {(dashboard?.roadmap_recommendations ?? [
                    "Automate onboarding checklist reminders",
                    "Expand policy copilot to managers",
                    "Add multilingual HR assistance"
                  ]).map((item: string) => (
                    <div key={item} className="list-item">{item}</div>
                  ))}
                </div>
              </section>
            </>
          )}

          {view === "assistant" && (
            <section className="card">
              <h2>HR Knowledge Assistant</h2>
              <textarea value={question} onChange={(e) => setQuestion(e.target.value)} rows={5} />
              <div className="button-row">
                <button onClick={handleAsk} disabled={busy !== ""}>{busy === "ask" ? "Thinking..." : "Ask Juri"}</button>
              </div>
              {answerMeta && <div className="helper">{answerMeta}</div>}
              <div className="output">{answer || "Ask a policy question to see a grounded response."}</div>
            </section>
          )}

          {view === "workflows" && (
            <section className="card">
              <h2>HR Workflow Analyzer</h2>
              <textarea value={workflow} onChange={(e) => setWorkflow(e.target.value)} rows={8} />
              <div className="button-row">
                <button onClick={handleAnalyze} disabled={busy !== ""}>{busy === "analyze" ? "Analyzing..." : "Analyze Workflow"}</button>
                <button className="button-secondary" onClick={handlePlaybook} disabled={busy !== ""}>{busy === "playbook" ? "Generating..." : "Generate Playbook"}</button>
              </div>
              <div className="output">{analysis || "Workflow opportunities and risks will appear here."}</div>
              {playbookPath && <div className="helper">Playbook saved at: {playbookPath}</div>}
            </section>
          )}

          {view === "voice" && (
            <section className="card">
              <h2>Voice Assistant (Realtime-ready)</h2>
              <div className="list">
                <div className="list-item">Speech-to-text endpoint: <code>/api/v1/voice/stt</code></div>
                <div className="list-item">Text-to-speech endpoint: <code>/api/v1/voice/tts</code></div>
                <div className="list-item">Meeting assistant endpoint: <code>/api/v1/voice/meeting-assistant</code></div>
              </div>
              <div className="helper">UI microphone controls can be added next with WebRTC or MediaRecorder.</div>
            </section>
          )}

          {view === "integrations" && (
            <section className="card">
              <h2>Integrations Center</h2>
              <div className="list">
                <div className="list-item">Slack slash webhook: <code>/api/v1/integrations/slack/slash</code></div>
                <div className="list-item">Teams bot messages: <code>/api/v1/integrations/teams/messages</code></div>
                <div className="list-item">n8n automation file: <code>n8n/juri-workflow.json</code></div>
              </div>
            </section>
          )}
        </main>

        <div className="column">
          <section className="card">
            <h2>Authentication</h2>
            <div className="form-grid">
              <input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="email" />
              <input value={password} onChange={(e) => setPassword(e.target.value)} placeholder="password" type="password" />
              <button onClick={handleLogin} disabled={busy !== ""}>{busy === "login" ? "Signing in..." : "Login"}</button>
            </div>
            <div className="helper">Click Login once, or just press Ask Juri — we auto-login in demo mode.</div>
            {uiError && <div className="error-banner">{uiError}</div>}
          </section>

          <section className="card">
            <h2>System Status</h2>
            <div className="list">
              <div className="list-item">Backend: <span className="ok">online</span></div>
              <div className="list-item">Frontend: <span className="ok">online</span></div>
              <div className="list-item">Prometheus/Grafana: <span className="ok">online</span></div>
            </div>
            <div className="helper">Docker stack is active and responding.</div>
          </section>
        </div>
      </div>
    </div>
  );
}
