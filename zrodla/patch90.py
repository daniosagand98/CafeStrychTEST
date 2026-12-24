# V5.10: widok pracownika na tabletach firmowych dla wybranych kont kierownika/admina
import sys
p='panel/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    if s.count(a)!=1: sys.exit('miss: '+a[:90])
    s=s.replace(a,b)
rep("function role(){return state.preview||state.profile?.role||'user'}",
    "function tabletWorker(){return !!(state.companyDevice&&state.profile?.tablet_worker_view&&['admin','manager'].includes(state.profile?.role))}\nfunction role(){if(tabletWorker())return 'user';return state.preview||state.profile?.role||'user'}")
rep("$('#rolePreview').classList.toggle('hide',state.profile?.role!=='admin');",
    "$('#rolePreview').classList.toggle('hide',state.profile?.role!=='admin'||tabletWorker());")
# przełącznik w kontach (tylko admin, tylko konta kierowników/adminów)
rep("""${canDeleteAccount(p)?`<button class="danger" onclick="deleteAccount('${p.id}')">Usuń konto</button>`:''}</div></div>`).join('')""",
    """${canDeleteAccount(p)?`<button class="danger" onclick="deleteAccount('${p.id}')">Usuń konto</button>`:''}</div>${isAdmin()&&['admin','manager'].includes(p.role)?`<div class="modRow twRow ${p.tablet_worker_view?'':'off'}"><span class="modIc">📟</span><div class="grow"><b>Na tabletach firmowych: widok pracownika</b><small>${p.tablet_worker_view?'Na tablecie firmowym widzi aplikację jak pracownik (bez utargu miesięcznego i ustawień). Na swoim telefonie – pełny widok.':'Na tabletach firmowych ma pełny widok swojej roli.'}</small></div><button type="button" class="modSwitch ${p.tablet_worker_view?'on':''}" role="switch" aria-checked="${!!p.tablet_worker_view}" aria-label="Widok pracownika na tabletach" onclick="setTabletWorker('${p.id}',${p.tablet_worker_view?'false':'true'})"><i></i></button></div>`:''}</div>`).join('')""")
rep("/* ---------- V5.4: TABLETY FIRMOWE ---------- */",
r"""window.setTabletWorker=async(id,on)=>{if(!isAdmin())return;const p=state.profiles.find(x=>x.id===id);
 if(on&&!confirm(`Włączyć widok pracownika na tabletach firmowych dla: ${p?.full_name||p?.email||'to konto'}?\n\nNa tablecie firmowym ta osoba nie zobaczy utargu miesięcznego, ustawień ani tabletów firmowych. Na swoim telefonie zachowa pełny widok.`))return;
 const r=await sb.rpc('set_tablet_worker_view',{p_user:id,p_on:on});if(r.error)return alert(/PGRST202|function|schema cache|tablet_worker_view/i.test((r.error.code||'')+r.error.message)?'Uruchom w Supabase skrypt sql/supabase_v5_11.sql.':r.error.message);
 if(p)p.tablet_worker_view=on;toast(`Widok pracownika na tabletach: ${on?'włączony':'wyłączony'}`);admin('overview')};
/* ---------- V5.4: TABLETY FIRMOWE ---------- */""")
rep(".modSwitch.on{",".twRow{margin-top:8px;padding:8px 10px}\n.modSwitch.on{")
rep('Cafe Strych Manager <span>V5.9.1</span>','Cafe Strych Manager <span>V5.10</span>')
rep('Cafe Strych Manager <b>V5.9.1</b> • 24.12.2026','Cafe Strych Manager <b>V5.10</b> • 24.12.2026')
open(p,'w',encoding='utf-8').write(s);print('ok')
# dopisane: odświeżenie listy jak przy toggleAccount
# dopisane: twRowHtml() użyte w accountsAdmin i accountsSection
