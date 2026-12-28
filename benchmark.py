"""Python 3.10+, standard library, no network. Run with python benchmark.py."""
from fractions import Fraction
from itertools import product
from random import Random
from statistics import mean
import json
from pathlib import Path

C, G = 20, 10
modes = list(product(range(4), repeat=6))
def instance(seed):
    r = Random(seed).randint
    jobs = []
    for _ in range(6):
        c,v,d,g,w,b = r(2,8),r(3,16),r(1,3),r(2,6),r(7,32),r(1,6)
        jobs.append([(0,0,0),(c,0,v),(d,g,w),(c+d,g,max(v,w)+b)])
    return jobs

def exact(jobs):
    table = {(0,0):(0,())}
    for options in jobs:
        nxt = {}
        for (cpu,gpu),(value,path) in table.items():
            for k,(c,g,v) in enumerate(options):
                key = cpu+c,gpu+g
                if key[0]<=C and key[1]<=G:
                    nxt[key] = max(nxt.get(key,(-1,())),(value+v,path+(k,)))
        table = nxt
    return max(table.values())

def greedy(jobs):
    items = sorted((-Fraction(v,c*G+g*C),i,k) for i,job in enumerate(jobs)
                   for k,(c,g,v) in enumerate(job) if k)
    picks=[0]*6
    cpu=gpu=value=0
    for _,i,k in items:
        c,g,v=jobs[i][k]
        if not picks[i] and cpu+c<=C and gpu+g<=G:
            cpu+=c;gpu+=g;value+=v;picks[i]=k
    return value,tuple(picks)

def score(jobs,path):
    cpu=gpu=value=0
    for job,k in zip(jobs,path):
        c,g,v=job[k]
        cpu+=c;gpu+=g;value+=v
    return value if cpu<=C and gpu<=G else -1

def evaluate(seed):
    jobs=instance(seed)
    opt,win=exact(jobs)
    baseline,picks=greedy(jobs)
    assert score(jobs,picks)==baseline
    values=[score(jobs,path) for path in modes]
    assert score(jobs,win)==max(values)==opt
    short=max(baseline,max(v for v,path in zip(values,modes) if path.count(0)>=4))
    marked=sum(v>baseline for v in values)
    p=marked/len(modes)
    # Marked amplitudes after one phase flip and diffusion are (3-4p)/sqrt(N).
    return dict(seed=seed,exact=opt,greedy=baseline,pair_control=short,
                best_path=win,greedy_path=picks,better=marked,
                ideal_grover=p*(3-4*p)**2,two_draws=1-(1-p)**2)

def run():
    rows=[evaluate(i) for i in range(61000,61200)]
    result=dict(cases=len(rows),enumerated=len(rows)*len(modes))
    for name in ('exact','greedy','pair_control'):
        regret=[(r['exact']-r[name])/r['exact'] for r in rows]
        result[name]=dict(points=sum(r[name] for r in rows),optimal=regret.count(0),
                          mean_regret=mean(regret),worst_regret=max(regret))
    for name in ('ideal_grover','two_draws'):
        result[name]=mean(r[name] for r in rows)
    print(json.dumps(result,indent=2))
    out=Path(__file__).resolve().parent/'results.json'
    out.write_text(json.dumps(dict(summary=result,cases=rows),indent=2)+'\n',encoding='utf8')

if __name__=='__main__':
    run()
