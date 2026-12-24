# V5.9.1: SMS potwierdzenia – informacja o 15 minutach oczekiwania
import sys
p='panel/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    if s.count(a)!=1: sys.exit('miss: '+a[:80])
    s=s.replace(a,b)
rep("Czekamy na Państwa – Plac Kaszubski 7 (w podwórzu), Gdynia. W razie zmian",
    "Czekamy na Państwa – Plac Kaszubski 7 (w podwórzu), Gdynia. Stolik trzymamy 15 minut od godziny rezerwacji – po tym czasie rezerwacja zostaje anulowana. W razie zmian")
rep('Cafe Strych Manager <span>V5.9</span>','Cafe Strych Manager <span>V5.9.1</span>')
rep('Cafe Strych Manager <b>V5.9</b> • 21.12.2026','Cafe Strych Manager <b>V5.9.1</b> • 24.12.2026')
open(p,'w',encoding='utf-8').write(s);print('ok')
