import React from "react";
import {createRoot} from "react-dom/client";
import "./style.css";

function App(){
 return <div>
  <nav><div className="logo">SURAKSHA</div><div className="navlinks"><a href="#how">How it works</a><a href="#network">Network</a><a href="#security">Security</a><a className="navbtn" href="#demo">Try Demo</a></div></nav>
  <section className="hero">
   <div className="heroCopy"><div className="eyebrow">VERIFIED EMERGENCY SAFETY NETWORK</div><h1>One signal.<br/><span>Coordinated help.</span></h1><p>Suraksha connects verified citizens, authorized responders and emergency command teams through one real-time safety network.</p><div className="buttons"><a className="primary" href="#demo">Launch Demo</a><a className="secondary" href="#how">See how it works →</a></div><div className="trust">● Verified identities &nbsp; ● Live incident alerts &nbsp; ● Real-time coordination</div></div>
   <div className="heroCard"><div className="live"><i></i> LIVE NETWORK</div><div className="big">24/7</div><div className="small">Emergency coordination</div><div className="alert"><b>🚨 Active incident</b><span>Location + timestamp received</span></div><div className="mini"><div>Response</div><strong>LIVE</strong></div></div>
  </section>
  <section id="how" className="section"><div className="eyebrow">HOW IT WORKS</div><h2>From one hold to a coordinated response.</h2><div className="cards"><Card n="01" t="Activate" d="Hold the emergency control for two seconds. The app captures the current emergency context."/><Card n="02" t="Locate" d="Location and timestamp are securely sent to the incident service."/><Card n="03" t="Coordinate" d="Authorized response dashboards receive the incident in real time."/><Card n="04" t="Resolve" d="Responders acknowledge, dispatch and close the incident with a traceable timeline."/></div></section>
  <section id="network" className="dark"><div className="eyebrow">THE NETWORK</div><h2>Built for people who need help — and people who can respond.</h2><div className="network"><div>👤<b>Verified Citizens</b><span>Emergency activation</span></div><div>🛡️<b>Responders</b><span>Availability + dispatch</span></div><div>🚓<b>Command Teams</b><span>Incident coordination</span></div><div>📡<b>Real-time Core</b><span>Live event delivery</span></div></div></section>
  <section id="security" className="section"><div className="eyebrow">SECURITY BY DESIGN</div><h2>Private by default. Auditable by architecture.</h2><div className="security"><span>✓ Role-based access</span><span>✓ Incident audit trail</span><span>✓ Controlled location sharing</span><span>✓ Real-time status updates</span></div></section>
  <section id="demo" className="cta"><h2>Build a safer response network.</h2><p>Open the mobile app and command center to run the live hackathon demonstration.</p><button>START SURAKSHA</button></section>
  <footer>© 2026 SURAKSHA · Prototype / Hackathon Build</footer>
 </div>
}
function Card({n,t,d}){return <div className="card"><div className="num">{n}</div><h3>{t}</h3><p>{d}</p></div>}
createRoot(document.getElementById("root")).render(<App/>);