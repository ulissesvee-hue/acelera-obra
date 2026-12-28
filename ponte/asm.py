import json,hashlib
P=json.load(open('parts.json'))
meta={'goleiro':('2026-12-26-ig-viral-goleiro-loja-de-material','carrossel'),
'tigre':('2026-12-26-ig-viral-tigre-prejuizo-186-lucro-245','carrossel'),
'janeiro':('2026-12-26-ig-reels-janeiro-treinar-vendedor-4-semanas','reels'),
'telha':('2026-12-27-ig-reels-telha-quebrou-temporal-balcao','reels')}
for k,(pid,t) in meta.items():
    fmt='Formato: 4:5, 1080x1350.' if t=='carrossel' else 'Formato: Reels 9:16, 1080x1920 (capa 9:16).'
    txt='\n\n'.join(P[k])+f"\n\n{fmt} Prazo da arte: 29/12 18h. Publicar em 30/12. Pauta no escritório: {pid}. Texto revisado pelo Eduardo aqui no ClickUp."
    open(k+'.md','w').write(txt)
    print(k,len(txt),hashlib.sha256(txt.encode()).hexdigest())
