"""Verify authored dataset only; never execute model output."""
import json
from pathlib import Path

def main():
    cases=json.loads(Path(__file__).with_name('cases.json').read_text())
    assert len(cases)==20 and len({c['id'] for c in cases})==20
    for case in cases:
        results=[]
        for variant in ('buggy','reference'):
            ns={}
            for f in case['files']:
                exec(compile(f[variant],f['path'],'exec'),ns)
            checks=[]
            for check in case['checks']:
                try: checks.append(bool(eval(check,ns)))
                except Exception: checks.append(False)
            results.append(checks)
        assert not all(results[0]), case['id']+' does not expose bug'
        assert all(results[1]), case['id']+' reference fails'
        print(case['id'], 'PASS')
    print('20/20 dataset cases verified; no API calls')
if __name__=='__main__': main()
