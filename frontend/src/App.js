import React, {useState} from 'react'; import axios from 'axios';
export default function App(){ const [sym,setSym]=useState('AAPL'); const [sugs,setSugs]=useState([]); const [err,setErr]=useState(null);
  async function get(){ setErr(null); try{ const r=await axios.post('http://localhost:8000/suggest',{symbol:sym}); setSugs(r.data.suggestions);}catch(e){ setErr(e.response?.data?.detail||e.message); setSugs([]);} }
  return (<div style={{padding:20,fontFamily:'Arial'}}><h1>Options Assistant - Beginner Mode</h1>
    <div><input value={sym} onChange={e=>setSym(e.target.value.toUpperCase())}/> <button onClick={get}>Get Suggestions</button></div>
    {err && <div style={{color:'red'}}>{err}</div>}
    <div style={{display:'grid',gridTemplateColumns:'repeat(auto-fit,minmax(300px,1fr))',gap:10,marginTop:20}}>
      {sugs.length===0 && <div>No suggestions</div>}
      {sugs.map((s,i)=>(<div key={i} style={{border:'1px solid #ddd',padding:10,borderRadius:6}}>
        <h3>{s.symbol} — {s.type}</h3>
        <div>Expiry: {s.expiry} | Strike: {s.strike||s.strike_short}</div>
        <div>Mid: {s.mid||s.credit_est} IV: {s.iv}</div>
        <div>PoP: {s.pop||s.pop_filtered} Liquidity:{s.liquidity}</div>
        <div>Sentiment: {s.sentiment?.label} ({s.sentiment?.score})</div>
        <button onClick={async ()=>{ const acct=prompt('Enter acctId'); if(!acct) return; const payload={acctId:acct,conid:s.conid||s.conid_short,price:s.mid||s.credit_est||0.5,quantity:1,action:s.type==='long_put'?'BUY':'SELL'}; try{ const r=await axios.post('http://localhost:8000/order',payload); alert(JSON.stringify(r.data.broker_response)); }catch(e){ alert(e.message);} }}>Place Demo Order</button>
      </div>))}
    </div></div>); }
