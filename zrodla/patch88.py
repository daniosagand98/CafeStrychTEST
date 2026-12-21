# V5.9: wybór rodzajów powiadomień (Powiadomienia → „Co ma przychodzić”)
import sys
p='panel/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    n=s.count(a)
    if n!=c: sys.exit(f'Expected {c} got {n}: {a[:90]}')
    s=s.replace(a,b)
# włączanie na nowym urządzeniu nie nadpisuje wybranych rodzajów – kopiuje je z innych urządzeń tej osoby
rep(""" const j=sub.toJSON(),row={user_id:state.user.id,endpoint:j.endpoint,p256dh:j.keys.p256dh,auth:j.keys.auth,device:deviceName(),notify_bookings:true,notify_messages:true,updated_at:new Date().toISOString()};let r=await sb.from('push_subscriptions').upsert(row,{onConflict:'endpoint'});if(r.error&&/notify_messages/.test(r.error.message||'')){delete row.notify_messages;r=await sb.from('push_subscriptions').upsert(row,{onConflict:'endpoint'})}""",
""" const j=sub.toJSON(),row={user_id:state.user.id,endpoint:j.endpoint,p256dh:j.keys.p256dh,auth:j.keys.auth,device:deviceName(),updated_at:new Date().toISOString()};
 {const prev=await safe('push_subscriptions',q=>q.select('*').eq('user_id',state.user.id).neq('endpoint',j.endpoint).order('updated_at',{ascending:false}).limit(1));if(prev[0])NOTIF_KINDS.forEach(k=>{if(k.key in prev[0])row[k.key]=prev[0][k.key]})}
 let r=await sb.from('push_subscriptions').upsert(row,{onConflict:'endpoint'});if(r.error&&/notify_/.test(r.error.message||'')){NOTIF_KINDS.forEach(k=>delete row[k.key]);r=await sb.from('push_subscriptions').upsert(row,{onConflict:'endpoint'})}""")
rep("window.disablePush=async()=>{",
r"""const NOTIF_KINDS=[
 {key:'notify_bugs',ic:'🐞',name:'Zgłoszenia błędów',desc:'Gdy ktoś z zespołu zgłosi błąd w aplikacji.',who:()=>isAdmin()},
 {key:'notify_chat',ic:'💬',name:'Wiadomości do mnie',desc:'Prywatne wiadomości na czacie i oznaczenia @Ty na czacie ogólnym.',who:()=>true},
 {key:'notify_messages',ic:'✉️',name:'Wiadomości od kierownika',desc:'Ogłoszenia i wiadomości wysłane przez kierownika.',who:()=>true},
 {key:'notify_bookings',ic:'📅',name:'Nowe rezerwacje',desc:'Każda nowa rezerwacja – ze strony i dodana przez zespół.',who:()=>canManage()},
 {key:'notify_swaps',ic:'🔁',name:'Zamiany zmian',desc:canManage()?'Prośby o zamianę i zamiany czekające na zatwierdzenie.':'Prośby o zamianę zmian i ich wynik.',who:()=>true},
 {key:'notify_chat_general',ic:'📣',name:'Czat ogólny – wszystkie wiadomości',desc:'Każda nowa wiadomość na czacie ogólnym (oznaczenia @Ty przychodzą zawsze, jeśli włączone są „Wiadomości do mnie”).',who:()=>true}];
function notifKindsHtml(rows){const kinds=NOTIF_KINDS.filter(k=>k.who());if(!rows.length)return `<section class="panel"><h3>Co ma przychodzić</h3><p class="muted">Najpierw włącz powiadomienia na tym urządzeniu – potem wybierzesz tutaj, o czym chcesz być powiadamiany.</p></section>`;
 const val=k=>rows.some(r=>r[k]!==false);
 return `<section class="panel"><h3>Co ma przychodzić</h3><small class="muted">Wybór dotyczy wszystkich Twoich urządzeń z powiadomieniami.</small><div class="modList" style="margin-top:10px">${kinds.map(k=>{const on=val(k.key);return `<div class="modRow ${on?'':'off'}"><span class="modIc">${k.ic}</span><div class="grow"><b>${k.name}</b><small>${k.desc}</small></div><button type="button" class="modSwitch ${on?'on':''}" role="switch" aria-checked="${on}" aria-label="${k.name}" onclick="toggleNotifKind('${k.key}',${on?'false':'true'})"><i></i></button></div>`}).join('')}</div></section>`}
window.toggleNotifKind=async(key,val)=>{const k=NOTIF_KINDS.find(x=>x.key===key);const r=await sb.from('push_subscriptions').update({[key]:val,updated_at:new Date().toISOString()}).eq('user_id',state.user.id);
 if(r.error)return alert(/notify_chat_general|column/i.test(r.error.message||'')?'Ta opcja wymaga aktualizacji bazy: uruchom w Supabase skrypt sql/supabase_v5_10.sql.':r.error.message);
 toast(`${k?.name||'Powiadomienia'}: ${val?'włączone':'wyłączone'}`);notificationsView()};
window.disablePush=async()=>{""")
rep("mine=await safe('push_subscriptions',q=>q.select('id,device,endpoint,created_at,updated_at').eq('user_id',state.user.id)",
    "mine=await safe('push_subscriptions',q=>q.select('*').eq('user_id',state.user.id)")
rep("""<small class="muted">${on?(mgr?'Dostaniesz powiadomienie o każdej nowej rezerwacji (ze strony i od zespołu) oraz o wiadomościach do Ciebie.':'Dostaniesz powiadomienie, gdy kierownik wyśle Ci wiadomość.')""",
    """<small class="muted">${on?'Poniżej wybierz, o czym chcesz dostawać powiadomienia.'""")
rep(""" <section class="panel"><h3>Twoje urządzenia z powiadomieniami</h3>""",""" ${notifKindsHtml(mine)}
 <section class="panel"><h3>Twoje urządzenia z powiadomieniami</h3>""")
rep("""<p class="muted hint">${mgr?'Powiadomienia o rezerwacjach dostają kierownicy i administratorzy, którzy je włączyli. Wiadomości – każdy, do kogo są wysłane.':'Powiadomienie przyjdzie, gdy kierownik wyśle wiadomość do Ciebie.'} Każdy telefon i komputer włącza się osobno.</p>""",
    """<p class="muted hint">Każdy telefon i komputer włącza się osobno, a wybór „Co ma przychodzić” obowiązuje na wszystkich Twoich urządzeniach.</p>""")
rep('Cafe Strych Manager <span>V5.8.5</span>','Cafe Strych Manager <span>V5.9</span>')
rep('Cafe Strych Manager <b>V5.8.5</b> • 12.12.2026','Cafe Strych Manager <b>V5.9</b> • 21.12.2026')
open(p,'w',encoding='utf-8').write(s); print('ok')
