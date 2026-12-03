import json,random,re
from pathlib import Path
src=Path('src')
groups=[]
for l in (src/'base.txt').read_text().splitlines():
 if not l.strip():continue
 bits=l.split('|')
 if re.fullmatch(r'\d\d',bits[0]):
  groups.append(dict(id=bits[0],title=bits[1],flow=bits[2].split(' > '),concepts=[],lessons=[],questions=[]))
 else:
  assert len(bits)==4,bits
  groups[-1]['concepts'].append(dict(title=bits[0],definition=bits[1],example=bits[2],trap=bits[3]))
byid={m['id']:m for m in groups}
for l in (src/'deep.txt').read_text().splitlines():
 id,title,body=l.split('|');byid[id]['lessons'].append(dict(title=title,body=body))
traps={m['id']:[] for m in groups}
for l in (src/'traps.txt').read_text().splitlines():
 id,t=l.split('|');traps[id].append(t)
for m in groups:
 assert len(m['concepts'])==10 and len(traps[m['id']])==10,m['id']
 rng=random.Random(int(m['id'])+3131)
 for i,c in enumerate(m['concepts']):
  other=m['concepts'][(i+3)%10]
  # Vary the truth combination: either two correct and one misconception, or two
  # misconceptions and one correct. Each false claim is authored, linked to its concept.
  if i%3==0:
   nxt=(i+1)%10
   props=[(c['definition'],True,'Correto: '+c['example']),(traps[m['id']][i],False,c['trap']),(traps[m['id']][nxt],False,m['concepts'][nxt]['definition'])]
  else:
   props=[(c['definition'],True,c['example']),(other['definition'],True,other['example']),(traps[m['id']][i],False,c['trap']+' '+c['definition'])]
  rng.shuffle(props)
  truth=tuple(i for i,p in enumerate(props) if p[1])
  combos=[(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2),()]
  opts=[truth]+rng.sample([a for a in combos if a!=truth],4);rng.shuffle(opts)
  names=['I','II','III']
  def label(x):
   return 'Somente '+ ' e '.join(names[k] for k in x)+'.' if x and len(x)<3 else ('I, II e III.' if len(x)==3 else 'Nenhuma afirmativa.')
  expl=' '.join(f'{names[j]} — {"verdadeira" if p[1] else "falsa"}. {p[2]}' for j,p in enumerate(props))
  m['questions'].append(dict(id=m['id']+'-c'+str(i+1),mode='comentada',topic=c['title'],stem='Julgue as proposições sobre '+m['title'].lower()+'.',statements=[p[0] for p in props],options=[label(o) for o in opts],correct=opts.index(truth),explanation=expl,optionNotes=[('Correta: ' if o==truth else 'Incorreta: ') + ('seleciona exatamente as proposições verdadeiras.' if o==truth else ('inclui '+', '.join(names[k] for k in o if k not in truth)+' (falsa). ' if any(k not in truth for k in o) else '')+('deixa de incluir '+', '.join(names[k] for k in truth if k not in o)+' (verdadeira).' if any(k not in o for k in truth) else '')) for o in opts]))
for l in (src/'cases.txt').read_text().splitlines():
 id,stem,*vals=l.split('|');assert len(vals)==6,(id,stem,vals)
 m=byid[id];idx=len([q for q in m['questions'] if q['mode']=='treino'])+1
 opts=vals[:5];correct=opts[0];random.Random(int(id)*100+idx).shuffle(opts)
 m['questions'].append(dict(id=id+'-t'+str(idx),mode='treino',topic=m['title'],stem=stem,options=opts,correct=opts.index(correct),explanation=vals[-1]))
meta=[
('Logística','A cadeia como um sistema de fluxos e decisões','route', 'A'),
('Logística','Capacidade, custo, prazo e responsabilidade','truck','A'),
('Logística','Políticas, cálculos e controle de materiais','boxes','A'),
('Logística','Do recebimento à expedição','warehouse','A'),
('Logística','Planejamento, fornecedor e custo total','cart','A'),
('Legislação','Regimes jurídicos, contratação e fiscalização','scale','A'),
('Finanças','Juros, descontos e porcentagem','calculator','A'),
('Finanças','Patrimônio, resultado e caixa','chart','A'),
('Administração','Pessoas, desempenho e organização','users','B'),
('Administração','Qualidade, ambiente, SST e PDCA','shield','B'),
('Administração','Ciclo de vida, manutenção e indicadores','tool','B'),
('Informática','Windows, Office e internet','monitor','B'),
('Informática','Proteção da informação e dados pessoais','lock','B'),
('Conhecimentos gerais','Interpretação, coesão e gramática','book','A'),
('Conhecimentos gerais','Proporção, funções, contagem e geometria','calculator','A')]
for m,(cat,desc,icon,priority) in zip(groups,meta):
 m.update(category=cat,description=desc,icon=icon,priority=priority,minutes=65 if m['id'] in ('03','06','07','08','15') else 45)
 assert len(m['questions'])==20,(m['id'],len(m['questions']))
 m['sources']=[dict(title='Edital nº 03/2026 — Anexo IV e item 7',url='https://transpetro.com.br/lumis/portal/file/fileDownload.jsp?fileId=4028908C9E22CAA601A1D65B7A37649E')]
 extra={'02':[('Lei 9.611/1998','https://planalto.gov.br/ccivil_03/leis/l9611.htm'),('ANTT: transporte multimodal','https://www.gov.br/antt/pt-br/assuntos/cargas/transporte-multimodal-de-cargas'),('ANTT: diferenças conceituais','https://www.gov.br/antt/pt-br/assuntos/cargas/transporte-multimodal-de-cargas/perguntas-frequentes')],
 '06':[('Lei 13.303/2016 — arts. 28 a 91','https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/lei/l13303.htm'),('Lei 14.133/2021 — texto vigente','https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm')],
 '13':[('Lei 13.709/2018 — texto compilado','https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm')]}
 m['sources'] += [dict(title=t,url=u) for t,u in extra.get(m['id'],[])]
d=src/'modules'; d.mkdir(exist_ok=True)
for m in groups:
 (d/(m['id']+'.js')).write_text('export default '+json.dumps(m,ensure_ascii=False,separators=(',',':'))+';\n')
(src/'curriculum.js').write_text('\n'.join(f'import m{m["id"]} from "./modules/{m["id"]}.js";' for m in groups)+'\nexport const modules = ['+','.join('m'+m['id'] for m in groups)+'];\n')
print('Módulos:',len(groups),'Conceitos:',sum(len(m['concepts']) for m in groups),'Aulas:',sum(len(m['lessons']) for m in groups),'Questões:',sum(len(m['questions']) for m in groups))
