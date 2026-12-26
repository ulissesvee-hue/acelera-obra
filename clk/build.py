import json,re,hashlib
T='/root/.claude/projects/-home-claude-acelera-obra/1fa5bf4a-7a65-5c62-9524-022f5a60b800/tool-results/'
files=['mcp-claude-artifacts-blob-1798321074948-gqstr6.txt','mcp-claude-artifacts-blob-1798321075801-y8466b.txt','mcp-claude-artifacts-blob-1798321077049-3r8epl.txt','mcp-claude-artifacts-blob-1798321077693-vurdnp.txt']
pautas={}
for l in open(T+'mcp-claude-artifacts-blob-1798321052952-o6is9q.txt'):
    if l.startswith('{'):
        d=json.loads(l); pautas[d['id']]=d
ids=['2026-12-24-ig-reels-balcao-enche-caixa-nao','2026-12-24-ig-viral-socio-balanca-loja-de-material','2026-12-25-ig-reels-100-duchas-primeiro-pedido-2027','2026-12-25-ig-viral-cabo-de-guerra-vendedor-de-balcao']
def clean(s): return s.replace('*','') if False else s
out={}
for pid,f in zip(ids,files):
    ent=[json.loads(l) for l in open(T+f) if l.startswith('{')]
    copy=[e for e in ent if e['data'].get('carrossel')][0]['data']
    leg=[e for e in ent if e['id'].endswith('-legenda')][0]['data']['conteudo'].strip()
    chk=[e for e in ent if e['data'].get('titulo','').startswith('Checar')][0]['data']['conteudo'].strip()
    blocks=[];prompts=[]
    for i,s in enumerate(copy['carrossel']['slides'],1):
        ln=[]
        t=s.get('titulo','');t2=s.get('titulo2') or s.get('destaque') or ''
        head=(t+(' '+t2 if t2 else '')).strip()
        if s.get('titulo_box'): head+=' '+s['titulo_box']
        if s.get('tipo')=='fechamento': head=(s.get('tag','')+' '+t+' '+t2)
        ln.append('### SLIDE %d —\n# %s'%(i,head.upper().replace('*','')))
        for k in ('apoio','texto','cta','cta_apoio','numero','numero_label','lista_titulo'):
            if s.get(k): ln.append(s[k] if k!='numero_label' else s[k])
        for it in s.get('itens',[]): ln.append('- '+it)
        for dd in s.get('dados',[]): ln.append('%s (%s): %s'%(dd['numero'],dd['label'],dd['rotulo']))
        if s.get('conclusao'): ln.append(s['conclusao'].replace('*',''))
        if s.get('fonte'): ln.append('Fonte: '+s['fonte'])
        blocks.append('\n'.join(ln))
        if s.get('prompt_imagem'): prompts.append('- Slide %d: %s'%(i,s['prompt_imagem']))
    c=copy['conteudo']
    roteiro=''
    m=re.search(r'## 2\) Roteiro final.*?(?=\n# CARROSSEL)',c,re.S)
    if m: roteiro='## ROTEIRO DO REELS\n'+m.group(0).split('\n',1)[1].strip()+'\n\n* * *\n\n'
    chkb=re.sub(r'^# .*\n','',chk).strip()
    prazo='28/12 18h'; pub='29/12'
    d=(roteiro+'Peça principal: imagem única (capa) ou carrossel de 5 slides conforme o texto abaixo.\n\n' if not roteiro else '')
    d+= ('Versão em 5 slides (cartelas / carrossel):\n\n' if roteiro else '')
    d+='\n\n* * *\n\n'.join(blocks)
    d+='\n\n* * *\n\n## LEGENDA\n'+leg
    if prompts: d+='\n\n## PROMPTS DE IMAGEM (sugestão)\n'+'\n'.join(prompts)
    d+='\n\n## CHECAGEM\n'+chkb
    d+='\n\nFormato: 4:5, 1080x1350. Prazo da arte: %s. Publicar em %s. Pauta no escritório: %s. Texto revisado pelo Eduardo aqui no ClickUp.'%(prazo,pub,pid)
    if roteiro: d=roteiro+d
    fn=pid+'.md'; open(fn,'w').write(d)
    h=hashlib.sha256(d.encode()).hexdigest()
    print(pid,len(d),h,pautas[pid]['data']['titulo'][:90])
