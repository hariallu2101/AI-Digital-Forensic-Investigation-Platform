import React, { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000";

function Card({title, value}) {
  return <div className="card"><div className="muted">{title}</div><div className="metric">{value}</div></div>;
}

export default function App() {
  const [cases, setCases] = useState([]);
  const [selected, setSelected] = useState(null);
  const [caseName, setCaseName] = useState("");
  const [investigator, setInvestigator] = useState("Investigator");
  const [message, setMessage] = useState("");

  async function loadCases() {
    const r = await fetch(`${API}/api/cases`);
    setCases(await r.json());
  }

  async function openCase(id) {
    const r = await fetch(`${API}/api/cases/${id}`);
    setSelected(await r.json());
  }

  async function createCase(e) {
    e.preventDefault();
    const r = await fetch(`${API}/api/cases`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({case_name: caseName, investigator, description: "Created from web dashboard"})
    });
    const data = await r.json();
    setCaseName("");
    setMessage(`Created case #${data.id}`);
    await loadCases();
    await openCase(data.id);
  }

  async function upload(endpoint, file, caseId) {
    const form = new FormData();
    form.append("case_id", caseId);
    form.append("file", file);
    const r = await fetch(`${API}${endpoint}`, {method:"POST", body:form});
    const data = await r.json();
    if (!r.ok) throw new Error(data.detail || "Analysis failed");
    return data;
  }

  async function handleFile(e, endpoint) {
    if (!selected || !e.target.files[0]) return;
    try {
      const data = await upload(endpoint, e.target.files[0], selected.id);
      setMessage(`${endpoint.includes("browser") ? "Browser" : "Network"} analysis complete: ${data.risk.severity} (${data.risk.score}/100)`);
      await openCase(selected.id);
    } catch (err) {
      setMessage(err.message);
    }
    e.target.value = "";
  }

  useEffect(() => { loadCases(); }, []);

  const risk = selected?.findings?.length
    ? Math.max(...selected.findings.map(x => x.score))
    : 0;

  return (
    <div className="app">
      <aside>
        <h1>DFI<span>AI</span></h1>
        <p className="muted">Digital Forensic Investigation</p>
        <div className="nav active">Dashboard</div>
        <div className="nav">Evidence</div>
        <div className="nav">Timeline</div>
        <div className="nav">Reports</div>
        <div className="legal">Use only with authorized evidence.</div>
      </aside>

      <main>
        <header>
          <div>
            <h2>Investigation Dashboard</h2>
            <p className="muted">AI-assisted forensic triage and evidence management</p>
          </div>
        </header>

        {message && <div className="notice">{message}</div>}

        <section className="grid4">
          <Card title="Cases" value={cases.length}/>
          <Card title="Evidence" value={selected?.evidence?.length ?? 0}/>
          <Card title="Findings" value={selected?.findings?.length ?? 0}/>
          <Card title="Risk Score" value={`${risk}/100`}/>
        </section>

        <section className="panel">
          <h3>Create Investigation Case</h3>
          <form onSubmit={createCase} className="form">
            <input value={caseName} onChange={e=>setCaseName(e.target.value)} placeholder="Case name" required/>
            <input value={investigator} onChange={e=>setInvestigator(e.target.value)} placeholder="Investigator"/>
            <button>Create Case</button>
          </form>
        </section>

        <section className="two">
          <div className="panel">
            <h3>Cases</h3>
            {cases.length === 0 && <p className="muted">No cases yet.</p>}
            {cases.map(c => (
              <button className={`case ${selected?.id===c.id ? "selected":""}`} key={c.id} onClick={()=>openCase(c.id)}>
                <b>#{c.id} {c.case_name}</b><small>{c.investigator}</small>
              </button>
            ))}
          </div>

          <div className="panel">
            <h3>Selected Case</h3>
            {!selected ? <p className="muted">Select a case to begin.</p> : (
              <>
                <p><b>{selected.case_name}</b> — {selected.investigator}</p>
                <div className="uploadRow">
                  <label className="upload">Analyze Browser History
                    <input type="file" onChange={e=>handleFile(e,"/api/analysis/browser")} />
                  </label>
                  <label className="upload">Analyze Network CSV
                    <input type="file" accept=".csv" onChange={e=>handleFile(e,"/api/analysis/network")} />
                  </label>
                  <a className="buttonLink" href={`${API}/api/reports/${selected.id}/pdf`} target="_blank">PDF Report</a>
                </div>

                <h4>Evidence</h4>
                <table>
                  <thead><tr><th>File</th><th>Size</th><th>SHA-256</th></tr></thead>
                  <tbody>
                    {selected.evidence.map(e=><tr key={e.id}><td>{e.filename}</td><td>{e.size}</td><td className="hash">{e.sha256}</td></tr>)}
                  </tbody>
                </table>

                <h4>Findings</h4>
                {selected.findings.map(f=>(
                  <div className="finding" key={f.id}>
                    <b>{f.severity} · {f.score}/100 · {f.title}</b>
                    <div>{f.details}</div>
                  </div>
                ))}

                <h4>Timeline</h4>
                <div className="timeline">
                  {selected.timeline.slice(0,20).map(t=>
                    <div key={t.id}><span>{t.event_time}</span><b>{t.source}</b><p>{t.description}</p></div>
                  )}
                </div>
              </>
            )}
          </div>
        </section>
      </main>
    </div>
  );
}
