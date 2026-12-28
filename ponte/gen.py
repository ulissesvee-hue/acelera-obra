import json,re,hashlib
src='/root/.claude/projects/-home-claude-acelera-obra/88d5a224-8d43-50a4-97de-6407186475c3/tool-results/mcp-claude-artifacts-blob-1798461508218-9po6pg.txt'
E={}
for l in open(src):
    if l.startswith('{'):
        r=json.loads(l);E[r['id']]=r['data']
cfg=[('goleiro','2026-12-26-ig-viral-goleiro-loja-de-material','tmy60ucifr8jkrd','tmy60ucifa6a9zi','carrossel'),
('tigre','2026-12-26-ig-viral-tigre-prejuizo-186-lucro-245','tmy60uhz1032ylh','tmy60uhz1tgilks','carrossel'),
('janeiro','2026-12-26-ig-reels-janeiro-treinar-vendedor-4-semanas','tmy60ujehct9jtk','tmy60ujehhb161b','reels'),
('telha','2026-12-27-ig-reels-telha-quebrou-temporal-balcao','tmy60uisazl6a9z','tmy60uisa1ewyxm','reels')]
def sec(t,start,ends):
    i=t.find(start)
    if i<0: return ''
    i+=len(start);j=len(t)
    for e in ends:
        k=t.find(e,i)
        if k>=0: j=min(j,k)
    return t[i:j].strip()
out={}
for key,pid,ce,ch,tipo in cfg:
    c=E[ce]['conteudo'];leg=E[ce+'-legenda']['conteudo'];chk=E[ch]['conteudo']
    parts=[]
    if tipo=='carrossel':
        body=sec(c,'# CARROSSEL',['## LEGENDA FINAL'])
        body=body.split('\n',1)[1].strip()  # drop heading remainder
        blocks=re.split(r'\n(?=SLIDE \d+ — )',body)
        sl=[]
        for b in blocks:
            m=re.match(r'SLIDE (\d+) — ([^\n]*)\n(.*)',b,re.S)
            if not m: continue
            n,tag,rest=m.groups()
            rest=rest.strip()
            first,_,more=rest.partition('\n')
            sl.append(f"### SLIDE {n} — {tag.strip()}\n# {first.strip()}\n{more.strip()}")
        parts.append('\n\n* * *\n\n'.join(sl))
    else:
        rot=sec(c,'## 2) Roteiro final',['## DIREÇÃO VISUAL'])
        rot=rot.split('\n',1)[1].strip() if rot.startswith('(') or rot.split('\n')[0].strip()=='' else rot
        capa=sec(c,'## 1) Capas',['## 2)'])
        parts.append('### ROTEIRO DO REELS (vertical 9:16)\n'+rot+'\n\n### CAPAS (a escolhida está marcada)\n'+capa)
    parts.append('* * *\n\n## LEGENDA\n'+leg.strip())
    pr=[]
    if tipo=='carrossel':
        for i,s in enumerate(E[ce]['carrossel']['slides'],1):
            if s.get('prompt_imagem'): pr.append(f"- Slide {i}: {s['prompt_imagem']}")
    else:
        m=re.search(r'\*\*Prompt da imagem de capa[^\n]*',c)
        if m: pr.append('- Capa: '+re.sub(r'^\*\*Prompt da imagem de capa[^:]*:\*\*\s*','',m.group(0)))
    if pr: parts.append('## PROMPTS DE IMAGEM (sugestão)\n'+'\n'.join(pr))
    resumo=sec(chk,'## Resumo',['\nVEREDITO'])
    ver=re.search(r'VEREDITO:[^\n]*',chk)
    urls=[]
    for u in re.findall(r'https?://[^\s\);,]+',chk):
        u=u.rstrip('.')
        if u not in urls: urls.append(u)
    parts.append('## CHECAGEM\n'+resumo+'\n\n'+(ver.group(0) if ver else '')+'\n\nFontes:\n'+'\n'.join('- '+u for u in urls))
    out[key]=parts
json.dump(out,open('parts.json','w'),ensure_ascii=False)
for k,v in out.items(): print(k,[len(x) for x in v])
