"""Standalone synthetic benchmark; model code is interpreted, never executed as Python."""
import argparse, ast, csv, hashlib, json, operator as op, os, time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BIN={ast.Add:op.add,ast.Sub:op.sub,ast.Mult:op.mul,ast.Div:op.truediv}
CMP={ast.Eq:op.eq,ast.NotEq:op.ne,ast.Lt:op.lt,ast.LtE:op.le,ast.Gt:op.gt,ast.GtE:op.ge,ast.Is:op.is_,ast.IsNot:op.is_not,ast.In:lambda a,b:a in b,ast.NotIn:lambda a,b:a not in b}
def expr(n,e):
    if isinstance(n,ast.Constant) and type(n.value) in (int,float,bool,type(None)) and (type(n.value) not in (int,float) or abs(n.value)<=10000): return n.value
    if isinstance(n,ast.Name) and n.id in e: return e[n.id]
    if isinstance(n,ast.BinOp) and type(n.op) in BIN: return BIN[type(n.op)](expr(n.left,e),expr(n.right,e))
    if isinstance(n,ast.Compare):
        a=expr(n.left,e)
        for o,b in zip(n.ops,n.comparators):
            b=expr(b,e)
            if not CMP[type(o)](a,b): return False
            a=b
        return True
    if isinstance(n,ast.IfExp): return expr(n.body if expr(n.test,e) else n.orelse,e)
    if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.Not): return not expr(n.operand,e)
    if isinstance(n,ast.BoolOp):
        for v in n.values:
            x=expr(v,e)
            if bool(x)==isinstance(n.op,ast.Or): return x
        return x
    if isinstance(n,ast.Subscript): return expr(n.value,e)[expr(n.slice,e)]
    if isinstance(n,ast.Call) and not n.keywords:
        args=[expr(a,e) for a in n.args]
        if isinstance(n.func,ast.Attribute) and n.func.attr=='get':
            obj=expr(n.func.value,e)
            if type(obj) is dict: return obj.get(*args)
        if isinstance(n.func,ast.Name) and n.func.id in ('min','max','abs'): return {'min':min,'max':max,'abs':abs}[n.func.id](*args)
    raise ValueError('Unsupported expression')
def function(code,original):
    if not isinstance(code,str) or len(code)>4000: raise ValueError('Invalid source size')
    t=ast.parse(code); old=ast.parse(original).body[0]
    if len(t.body)!=1 or not isinstance(t.body[0],ast.FunctionDef): raise ValueError('Expected one function')
    f=t.body[0]
    if f.name!=old.name or ast.dump(f.args)!=ast.dump(old.args) or f.decorator_list or f.returns or len(list(ast.walk(t)))>100: raise ValueError('Invalid signature or complexity')
    allowed=(ast.Module,ast.FunctionDef,ast.arguments,ast.arg,ast.Return,ast.If,ast.Assign,ast.Name,ast.Load,ast.Store,ast.Constant,ast.BinOp,ast.Compare,ast.IfExp,ast.UnaryOp,ast.BoolOp,ast.Subscript,ast.Call,ast.Attribute,*BIN,*CMP,ast.Not,ast.And,ast.Or)
    for n in ast.walk(t):
        if not isinstance(n,allowed): raise ValueError('Unsupported syntax')
        if isinstance(n,ast.Attribute) and n.attr!='get': raise ValueError('Unsupported attribute')
        if isinstance(n,ast.Call) and not (isinstance(n.func,ast.Name) and n.func.id in ('min','max','abs') or isinstance(n.func,ast.Attribute) and n.func.attr=='get'): raise ValueError('Unsupported call')
        if isinstance(n,ast.Assign) and (len(n.targets)!=1 or not isinstance(n.targets[0],ast.Name)): raise ValueError('Unsupported assignment')
        if isinstance(n,ast.Constant) and (type(n.value) not in (int,float,bool,type(None)) or type(n.value) in (int,float) and abs(n.value)>10000): raise ValueError('Unsupported literal')
    def block(body,e):
        for n in body:
            if isinstance(n,ast.Return): return True,expr(n.value,e)
            if isinstance(n,ast.Assign): e[n.targets[0].id]=expr(n.value,e)
            elif isinstance(n,ast.If):
                done,val=block(n.body if expr(n.test,e) else n.orelse,e)
                if done:return done,val
            else: raise ValueError('Unsupported statement')
        return False,None
    def call(*args): return block(f.body,dict(zip([a.arg for a in f.args.args],args)))[1]
    return f.name,call

def score(case,files):
    expected={f['path']:f['buggy'] for f in case['files']}
    if set(files)!=set(expected): raise ValueError('Expected exact file set')
    ns=dict(function(files[p],src) for p,src in expected.items())
    failures=[]
    for check in case['checks']:
        try: ok=bool(eval(check,{'__builtins__':{}},ns)) # authored checks only; model source never eval/exec
        except Exception: ok=False
        if not ok: failures.append(check)
    return failures

def main():
    p=argparse.ArgumentParser();p.add_argument('--env');p.add_argument('--cases',default='discount,ratio,invoice');p.add_argument('--out',default='pilot');p.add_argument('--budget',type=int,default=15);p.add_argument('--dry-run',action='store_true');a=p.parse_args()
    raw=(ROOT/'cases.json').read_bytes(); cases=json.loads(raw); selected=[c for c in cases if a.cases=='all' or c['id'] in a.cases.split(',')]
    if not selected: p.error('No selected cases')
    if a.dry_run:
        for c in cases:
            assert score(c,{f['path']:f['buggy'] for f in c['files']})
            assert not score(c,{f['path']:f['reference'] for f in c['files']})
        print('20/20 interpreter checks passed; no API calls');return
    from dotenv import load_dotenv
    from google import genai
    from google.genai import types
    load_dotenv(a.env or ROOT/'.env'); model=os.environ['GEMINI_MODEL']; client=genai.Client(api_key=os.environ['GEMINI_API_KEY'],http_options=types.HttpOptions(timeout=60000,retry_options=types.HttpRetryOptions(attempts=1)))
    out=Path(a.out);out.mkdir(exist_ok=True); log=out/'attempts.jsonl'; meta={'model':model,'dataset':hashlib.sha256(raw).hexdigest(),'cases':[c['id'] for c in selected],'protocol':1}; mp=out/'metadata.json'
    if mp.exists() and json.loads(mp.read_text())!=meta: raise SystemExit('Use a new output directory for changed settings')
    mp.write_text(json.dumps(meta,indent=2)); rows=[json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
    def save(row):
        rows.append(row)
        with log.open('a',encoding='utf8') as f: f.write(json.dumps(row)+'\n')
    def export():
        summary=[]
        for c in selected:
            for mode in 'ABC':
                r=[x for x in rows if x['case']==c['id'] and x['mode']==mode]; valid=[x for x in r if x['status']!='provider_error']
                summary.append(dict(case=c['id'],mode=mode,requests=len(r),first_success=bool(valid and valid[0]['status']=='pass'),success=any(x['status']=='pass' for x in valid),status=valid[-1]['status'] if valid else 'unobserved',seconds=round(sum(x['seconds'] for x in r),3)))
        (out/'summary.json').write_text(json.dumps(summary,indent=2));
        with (out/'summary.csv').open('w',newline='') as f: w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    used=0
    try:
        for c in selected:
            for mode in 'ABC':
                prev=[x for x in rows if x['case']==c['id'] and x['mode']==mode and x['status']!='provider_error']; limit=3 if mode=='C' else 1
                while len(prev)<limit and not any(x['status']=='pass' for x in prev):
                    if used>=a.budget:return
                    info=[{'path':f['path'],'signature':f['buggy'].splitlines()[0],**({'source':f['buggy']} if mode!='A' else {})} for f in c['files']]
                    prompt='Return JSON object {"files": {"filename.py": "complete corrected Python function"}}. Preserve exact signatures and include every listed file. Use simple arithmetic, comparisons, conditionals, assignments, dict.get, min/max/abs; no imports or other calls. Issue: '+c['issue']+'\nFiles: '+json.dumps(info)
                    if prev: prompt+='\nPrevious attempt and evaluation feedback: '+json.dumps({k:prev[-1].get(k) for k in ('files','feedback')})
                    if used:time.sleep(5)
                    used+=1; start=time.monotonic(); row=dict(case=c['id'],mode=mode,attempt=len(prev)+1)
                    try: response=client.models.generate_content(model=model,contents=prompt,config=types.GenerateContentConfig(response_mime_type='application/json',temperature=0))
                    except Exception as e:
                        row.update(status='provider_error',feedback=type(e).__name__,seconds=time.monotonic()-start);save(row);print('Provider error; stopped. Resume with same command.');return
                    try:
                        files=json.loads(response.text)['files']; row['files']=files; failures=score(c,files);row.update(status='fail' if failures else 'pass',feedback=failures)
                    except Exception as e: row.update(status='invalid',feedback=type(e).__name__+': '+str(e)[:200])
                    row['seconds']=time.monotonic()-start;save(row);prev.append(row);print(c['id'],mode,row['attempt'],row['status'],flush=True)
    finally:export()
if __name__=='__main__':main()
