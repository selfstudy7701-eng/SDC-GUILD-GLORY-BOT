const toast=document.getElementById("toast");
function notify(message){toast.textContent=message;toast.classList.add("show");setTimeout(()=>toast.classList.remove("show"),2400)}
async function refreshStatus(){const el=document.getElementById("panelStatus");el.textContent="CHECKING";try{const r=await fetch("/api/status");if(!r.ok)throw new Error();const d=await r.json();el.textContent=d.status==="dashboard_ready"?"ONLINE":"CHECK";notify("Website status refreshed");}catch(e){el.textContent="OFFLINE";notify("Could not reach the server");}}
document.getElementById("refreshBtn").addEventListener("click",refreshStatus);
document.getElementById("accountInfo").addEventListener("click",()=>notify("Account integration is not configured yet."));
refreshStatus();
