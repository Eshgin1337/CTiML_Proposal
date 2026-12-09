"""Recompute report metrics from the team repository, attention branches and embedding CSVs."""
import argparse
import gzip
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import rankdata

def read_rows(path):
    op = gzip.open if path.suffix == '.gz' else open
    with op(path,'rt') as f:
        return [json.loads(s) for s in f]

def auc(y, s):
    y = np.asarray(y, bool)
    n = y.sum()
    return (rankdata(s)[y].sum() - n*(n+1)/2)/(n*(len(y)-n))

def fit_predict(train, test, fields):
    x = train[fields].values
    z = test[fields].values
    y = train.leak.to_numpy(dtype=float)
    # Fit every preprocessing statistic on the training tasks.
    med = np.nanmedian(x, axis=0)
    x = np.where(np.isfinite(x), x, med)
    mu, sd = x.mean(0), x.std(0) + 1e-9
    x = np.column_stack([np.ones(len(x)), (x-mu)/sd])
    z = np.column_stack([np.ones(len(z)), (np.where(np.isfinite(z), z, med)-mu)/sd])
    def loss(w):
        a = np.einsum("ij,j->i", x, w)
        return (np.logaddexp(0,a).sum() - np.dot(y, a) + .5*(w[1:]@w[1:]),
                np.einsum("ij,i->j", x, expit(a)-y) + np.r_[0.,w[1:]])
    fit = minimize(loss, np.zeros(x.shape[1]), jac=True, method='BFGS', options={'gtol':1e-6})
    assert np.linalg.norm(fit.jac)<1e-4
    result = expit(np.einsum("ij,j->i", z, fit.x))
    assert np.isfinite(result).all()
    return result

def average_precision(y, p):
    order = np.argsort(-p,kind='stable')
    ordered = p[order]
    hits = np.cumsum(np.asarray(y,dtype=int)[order])
    end = np.r_[np.flatnonzero(ordered[:-1]!=ordered[1:]),len(p)-1]
    return np.dot(np.diff(np.r_[0,hits[end]]), hits[end]/(end+1))/hits[-1]

def grouped_predictions(df, fields, source=None):
    if source is None:
        source = df
    groups = df.groupby('task').indices
    for seed in range(5):
        tasks = np.array(sorted(groups))
        np.random.default_rng(seed).shuffle(tasks)
        p = np.zeros(len(df))
        for fold in range(5):
            hold = df.task.isin(tasks[fold::5])
            p[hold] = fit_predict(source[~source.task.isin(tasks[fold::5])],df[hold],fields)
        yield p

def grouped_scores(df, fields, source=None):
    groups = df.groupby('task').indices
    scores, ap, within = [], [], []
    for p in grouped_predictions(df, fields, source):
        scores.append(auc(df.leak, p))
        ap.append(average_precision(df.leak,p))
        yes = total = 0
        for idx in groups.values():
            leak = df.leak.values[idx]
            if leak.all() or not leak.any(): continue
            diff = p[idx][leak,None]-p[idx][~leak]
            yes += (diff>0).sum()+.5*(diff==0).sum()
            total += diff.size
        within.append(yes/total)
    return np.round([np.mean(scores), np.mean(within),np.mean(ap)],3).tolist()

def word(t):
    s = t.strip().lower()
    return s if re.search('[a-z0-9]',s) else ''

def feats(row, orig):
    ot = [word(t) for t in orig['tokens'][1:]]
    rt = [word(t) for t in row['tokens'][1:]]
    os, rs = set(filter(None,ot)), set(filter(None,rt))
    valid = np.array([bool(t) for t in ot])
    keep = np.array([t in rs for t in ot])
    doc = valid & (np.array(orig['region'][1:])=='docstring')
    def retain(weights, mask):
        w = np.array(weights[1:])[mask]
        return w@keep[mask]/w.sum() if w.sum() else np.nan
    at = np.array(row['attn'][1:])
    return dict(id=row['id'],lp=row.get('solution_logprob_mean',np.nan),
                ret=keep[valid].mean(),jac=len(os&rs)/len(os|rs),
                att=retain(orig['attn'],valid),late=retain(orig['attn_by_depth'][-1],valid),
                doc=retain(orig['attn'],doc),shared=at@np.array([t in os for t in rt])/at.sum())

def analyze(repo, artifacts, embeddings):
    one = pd.DataFrame(read_rows(repo/'data/renamed_codegen/scored.jsonl'))
    seven = pd.DataFrame(read_rows(artifacts/'7b_eval/scored_7b.jsonl'))
    one['alias'] = '1b_'+one.model
    seven['alias'] = '7b_'+seven.model.str.split('_').str[-1]
    scores = pd.concat([one,seven],ignore_index=True)
    scores['leak'] = scores.verbatim | (scores.edit_similarity>=.95)
    inputs = {x['id'] for x in read_rows(repo/'data/renamed_codegen/inputs.jsonl')}
    assert len(inputs)==1524
    published = pd.read_csv(artifacts/'7b_eval/summary.csv')
    manifest = json.loads(next((repo/'data/manifests').glob('*first5*.json')).read_text())
    mids = {(r['original_problem_id'],f'p{i}'):m['mutation_id'] for r in manifest['eligible_problems'] for i,m in enumerate(r['selected_mutations'],1)}
    for alias, group in scores.groupby('alias'):
        assert len(group)==1524 and set(group.id)==inputs
        rewrite = group[group.variant!='orig']
        for (cond, is_static), cell in group.groupby(['condition',group.variant=='orig']):
            bench = 'HumanEval' if is_static else 'DyCodeEval'
            pub = published[(published.model==cell.model.iloc[0])&(published.prompt==bench)&(published.condition==cond)].iloc[0]
            assert np.isclose(pub.pass_rate,cell.passed.mean()) and pub.verbatim==cell.verbatim.sum()
        g = rewrite[rewrite.condition=='original'].groupby('task').verbatim.sum()
        print(alias,'tasks any/mix/all exact',sum(g>0),sum((g>0)&(g<5)),sum(g==5))
        p = rewrite.groupby(['task','condition']).passed.mean().unstack()
        d = p.original-p.renamed
        rng=np.random.default_rng(66)
        boot=rng.choice(d.values,size=(10000,len(d))).mean(1)
        print('drop + CI',np.round(100*np.r_[d.mean(),np.percentile(boot,[2.5,97.5])],2))
    transfer={}
    for f in sorted((artifacts/'attention').glob('*.jsonl.gz')):
        alias = f.name.split('.')[0]
        rows = read_rows(f)
        assert len(rows)==1524 and {r['id'] for r in rows}==inputs
        lookup = {r['id']:r for r in rows}
        lifts=[]
        for r in rows:
            if r['variant']!='orig' or r['condition']!='original': continue
            a=np.array(r['attn_by_depth'][-1][1:]); a/=a.sum()
            regions=np.array(r['region'][1:])
            lifts.append([a[regions==tag].sum()/(regions==tag).mean() if tag in regions else np.nan for tag in ['name','params','docstring','examples','other']])
        print(alias,'sink and lift',round(np.mean([r['attn'][0] for r in rows]),3),np.round(np.nanmean(lifts,axis=0),2))
        if alias.endswith('base') or alias.startswith('3b'): continue
        feats_df = pd.DataFrame([feats(r,lookup[r['task']+'__orig__'+r['condition']]) for r in rows if r['variant']!='orig'])
        df = scores[scores.alias==alias].merge(feats_df,on='id',validate='one_to_one')
        for cond,g in df.groupby('condition'):
            g=g.reset_index(drop=True)
            sets={'words':['ret','jac'],'attention':['att','late','doc','shared']}
            if alias.startswith('1b'):
                k=alias.split('_')[-1]
                emb=pd.read_csv(embeddings/f'humaneval_description_similarity_{k}-prose-{cond}_mutation_scores.csv')
                lookup_emb={(r.original_problem_id,r.mutation_id):r.cosine_similarity for r in emb.itertuples()}
                g['cos']=[lookup_emb[(t,mids[t,v])] for t,v in zip(g.task,g.variant)]
                sets.update(cos=['cos'],lp=['lp'],combined=['lp','att','late','doc','shared'])
            print(alias,cond,'leak',sum(g.leak),{name:grouped_scores(g,cols) for name,cols in sets.items()})
            if cond=='original' and alias.startswith('1b'):
                for cutoff in (.9, .95, 1.):
                    target = g.verbatim if cutoff == 1. else g.edit_similarity >= cutoff
                    print('fixed likelihood AUC', alias, cutoff, round(auc(target, g.lp), 3))
                transfer[alias]=g.copy()
                base=one[one.model=='base'].set_index('id').passed
                g['infl']=g.passed.astype(float)-g.id.map(base).astype(float)
                orig=g.groupby('task')[['leak','infl','passed']].mean()
                sel=g.sort_values(['lp','variant']).groupby('task').first()[['leak','infl','passed']].astype(float)
                d=(orig.infl-sel.infl).values
                boot=np.random.default_rng(66).choice(d,size=(10000,len(d))).mean(1)
                print('filter random / min, CI diff',orig.mean().round(4).to_dict(),sel.mean().round(4).to_dict(),np.percentile(boot,[2.5,97.5]).round(4))
    for target in transfer:
        source=next(m for m in transfer if m!=target)
        print('TRANSFER',source,target,grouped_scores(transfer[target],['lp'],source=transfer[source]))
    print(scores[(scores.alias=='1b_full')&(scores.task=='HumanEval_18')&(scores.condition=='original')][['variant','passed','verbatim','edit_similarity','generated_body']].to_string(index=False))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for a in ['repo','artifacts','embeddings']:p.add_argument('--'+a,type=Path,required=True)
    a=p.parse_args();analyze(a.repo,a.artifacts,a.embeddings)
