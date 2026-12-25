from pathlib import Path
import json
def read(n):return Path(n).read_text(encoding='utf8')
def encode(d):return json.dumps(d,ensure_ascii=False,indent=2)
def save(n,d):Path(n).write_text(d,encoding='utf8')
r,l=[json.loads(read('data/'+n+'.json')) for n in ['recipes','links']]
cards=[]
for g,line,defs in zip('察 定 关系 判断 欲望 行动 条件 路径 时量 权限 应对'.split(),read('cards.txt').splitlines(),read('moves.txt').splitlines(),strict=True):
 for t,d in zip(line.split(),defs.split('|'),strict=True):
  cards.append(dict(id=len(cards)+1,name=t,group=g,move=d))
assert len(cards)==144 and len(l)==37
guide=read('GUIDE.md')
md=guide+'\n## 按需检索\n每条打法后为推荐牌号与连接编号。配对为试用建议，非固定顺序。\n'
for i,(m,line) in enumerate(zip([m for v in r.values() for m in v['methods']],read('routes.txt').splitlines(),strict=True),1):
 a,b=[list(map(int,t.split())) for t in line.split('|')]
 assert all(1<=j<=144 for j in a) and all(1<=j<=37 for j in b)
 m.update(id='M%02d'%i,cards=a,links=b)
assert i==37
for name,v in r.items():
 assert len(v['terms'])==24 and len(v['loop'])==6
 md+='\n### '+name+'\n'+'\n'.join(v['summary'])+'\n'
 for m in v['methods']:md+=f"{m['id']} {m['机制']} · {m['作用']} → "+' '.join(map(str,m['cards']))+' / '+' '.join('L%02d'%n for n in m['links'])+'\n'
 md+=v['check']+'\n'
md+='\n## 策略牌\n'+''.join(f"{x['id']:03} {x['group']}·{x['name']} {x['move']}\n" for x in cards)
md+='\n## 连接\n'+''.join(f"{x['id']} {x['name']} {x['ask']}\n" for x in l)
md+='\n## 二十四时位对照（每次只取相关的一项）\n'
for j in range(24):
 t=r['达成']['terms'][j]
 md+='\n### '+t['节气']+' · '+t['共同结构问题']+'\n'+''.join(n+' / '+v['terms'][j]['本系落点']+'\n' for n,v in r.items())
demo=read('example.md')
save('编剧策略库.md',md+'\n'+demo)
d=dict(guide=guide,recipes=r,links=l,cards=cards,demo=demo)
save('data/studio.json',encode(d))
save('编剧工作台.html',read('studio.in').replace('/*LIB*/',encode(d).replace('<',r'\u003c')))
