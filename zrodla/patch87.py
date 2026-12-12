# V5.8.5: poprawki z raportu błędów (payMethod po zamknięciu okna, state.user po wylogowaniu, szum window.ethereum)
import sys
def fix(p,pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: sys.exit(f'{p}: expected 1 got {n}: {a[:90]}')
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
NOISE=("/_AutofillCallbackHandler|__gCrWeb|instantSearchSDKJSBridge|webkit\\.messageHandlers|zaloJSV2/",
       "/_AutofillCallbackHandler|__gCrWeb|instantSearchSDKJSBridge|webkit\\.messageHandlers|zaloJSV2|window\\.ethereum|ethereum\\.|solana|tronWeb|phantom/")
fix('panel/index.html',[
 NOISE,
 # płatność: metodę czytamy od razu, a jeśli okno zamknięto w trakcie synchronizacji – przerywamy
 ("""async()=>{const sv=$('#modalSave');if(sv){sv.disabled=true;sv.textContent='Zapisywanie…'}
 if(navigator.onLine&&!netDown){await flushOutbox();if(!outbox.length&&!netDown)await loadPos()}if(sv){sv.disabled=false;sv.textContent='Zapisz'}""",
  """async()=>{const sv=$('#modalSave'),method0=$('#payMethod')?.value||'card';if(sv){sv.disabled=true;sv.textContent='Zapisywanie…'}
 if(navigator.onLine&&!netDown){await flushOutbox();if(!outbox.length&&!netDown)await loadPos()}if(sv){sv.disabled=false;sv.textContent='Zapisz'}
 if(!$('#payMethod')){toast('Płatność przerwana – okno zostało zamknięte. Spróbuj jeszcze raz.');return}"""),
 ("method=$('#payMethod').value,prev=o.status","method=$('#payMethod')?.value||method0,prev=o.status"),
 # po wylogowaniu nic się już nie rysuje
 ("function view(v){state.page=null;","function view(v){if(!state.user)return;state.page=null;"),
 ("reloadTimer=setTimeout(async()=>{if(posBusy||netDown){livePending=true;return}","reloadTimer=setTimeout(async()=>{if(!state.user)return;if(posBusy||netDown){livePending=true;return}"),
 ("<p>${esc(state.user.email||'')}</p>","<p>${esc(state.user?.email||'')}</p>"),
 ("reporter_email:state.user.email||null","reporter_email:state.user?.email||null"),
 ("(state.profile?.full_name||state.user.email||'?')","(state.profile?.full_name||state.user?.email||'?')"),
 ('Cafe Strych Manager <span>V5.8.4</span>','Cafe Strych Manager <span>V5.8.5</span>'),
 ('Cafe Strych Manager <b>V5.8.4</b> • 25.11.2026','Cafe Strych Manager <b>V5.8.5</b> • 12.12.2026'),
])
fix('zrodla/strona-szablon.html',[NOISE,("Strona v1.9.3 · aktualizacja 04.12.2026","Strona v1.9.4 · aktualizacja 12.12.2026")])
print('ok')
# (V5.8.5) dopisane: przerwanie także gdy okno zamknięte (#modal nie jest open)
