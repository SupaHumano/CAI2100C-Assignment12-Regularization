"""Validate evidence structure and arithmetic, not dataset provenance or independent execution."""
import json, math, sys
from pathlib import Path
EXPECTED = {('Baseline', 0.0)} | {(m,v) for m in ('L1','L2') for v in (.001,.01,.1,1.,10.)} | {('Dropout',v) for v in (.35,.45,.5)}
def require(ok, message):
    if not ok: raise ValueError(message)
def validate(p):
    require(p.get('dataset')=='MNIST','Not a full MNIST run')
    require(p.get('dataset_sha256')=='731c5ac602752760c8e48fbffcf8c3b850d9dc2a2aedcf2cc48468fc17b673d1','Missing official dataset hash')
    require(p.get('counts')=={'train':54000,'validation':6000,'test':10000},'Wrong partition sizes')
    require((p.get('epochs'),p.get('width'),p.get('batch_size'),p.get('seed'))==(10,500,128,128),'Wrong experiment settings')
    rows=p.get('models',[])
    require(len(rows)==14 and {(r['method'],r['value']) for r in rows}==EXPECTED,'Missing or repeated configuration')
    require(len({r['name'] for r in rows})==14,'Duplicate model name')
    require(set(p.get('histories',{}))=={r['name'] for r in rows},'Missing model history')
    for r in rows:
        name=r['name']
        require(name==f"{r['method'].lower()}_{r['value']:g}".replace('.','p'),f'{name}: wrong identifier')
        require(r['epochs']==10 and r['parameters']==1399510,f'{name}: wrong architecture/epochs')
        for k,n in [('train_accuracy',54000),('validation_accuracy',6000),('test_accuracy',10000)]:
            v=r[k];require(math.isfinite(v) and 0<=v<=1 and abs(v*n-round(v*n))<1e-5,f'{name}: invalid {k}')
        for k in ('validation_macro_f1','test_macro_f1'):
            require(math.isfinite(r[k]) and 0<=r[k]<=1,f'{name}: invalid {k}')
        for k in ('validation_cross_entropy','test_cross_entropy'):
            require(math.isfinite(r[k]) and r[k]>=0,f'{name}: invalid {k}')
        for k,target in [('train_validation_gap','validation_accuracy'),('train_test_gap','test_accuracy')]:
            require(abs(r[k]-(r['train_accuracy']-r[target]))<1e-9,f'{name}: inconsistent gap')
        h=p['histories'][name]
        for k in ('accuracy','val_accuracy','loss','val_loss'):
            require(len(h[k])==10 and all(math.isfinite(v) and (0<=v<=1 if 'accuracy' in k else v>=0) for v in h[k]),f'{name}: invalid {k} history')
        require(abs(h['val_accuracy'][-1]-r['validation_accuracy'])<1e-5,f'{name}: final validation mismatch')
    winners={}
    for k in ('L1','L2','Dropout','Overall'):
        candidates=[r for r in rows if k=='Overall' or r['method']==k]
        winners[k]=min(candidates,key=lambda r:(-r['validation_accuracy'],-r['validation_macro_f1'],r['validation_cross_entropy'],r['name']))['name']
    require(p.get('winners')==winners,'Winner selection inconsistent with validation rankings')
    return {'status':'PASS — structural and arithmetic checks only','configurations':14,'winners':winners,'selected':{k:next(r for r in rows if r['name']==v) for k,v in winners.items()}}
if __name__=='__main__':
    print(json.dumps(validate(json.loads(Path(sys.argv[1]).read_text())),indent=2))
