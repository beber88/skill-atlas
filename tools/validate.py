#!/usr/bin/env python3
"""Validate catalog integrity, discovery metadata, eval briefs and ZIP boundaries."""
from pathlib import Path
import json,hashlib,re,zipfile,collections
from atlas import ROOT,catalog,select,verify

def main():
    packages=catalog();names=[p['name'] for p in packages]
    assert len(names)==129 and len(set(names))==129,'Expected 129 unique packages'
    categories=collections.Counter()
    for p in packages:
        folder=select(p['name']);meta=verify(folder);assert meta['name']==p['name']
        text=(folder/'SKILL.md').read_text();front=text.split('---',2)[1]
        assert f'name: {p["name"]}' in front
        match=re.search(r'^description: (.+)$',front,re.M);desc=json.loads(match.group(1))
        assert 40<len(desc)<1024
        assert 'allow_implicit_invocation: true' in (folder/'agents/openai.yaml').read_text()
        assert 'disable-model-invocation: true' not in front
        for heading in ['## Choose this workflow','## Delivery contract','## Check before calling it done','## Tool boundary']:assert heading in text
        cases=json.loads((folder/'evals.json').read_text());assert len(cases['cases'])==4
        assert {c['kind'] for c in cases['cases']}=={'should-select','should-not-own','behavior'}
        assert cases['status']=='authored-not-behaviorally-executed'
        archive=ROOT/'dist'/(p['name']+'.zip')
        with zipfile.ZipFile(archive) as z:
            expected={p['name']+'/'+str(f.relative_to(folder)) for f in folder.rglob('*') if f.is_file()}
            assert set(z.namelist())==expected
            for member in z.namelist():
                assert '..' not in Path(member).parts and not member.startswith('/')
                assert z.read(member)==(folder/Path(member).relative_to(p['name'])).read_bytes()
        categories[p['category']]+=1
    for line in (ROOT/'dist/SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ');assert re.fullmatch(r'atlas-[a-z0-9-]+\.zip',name)
        assert hashlib.sha256((ROOT/'dist'/name).read_bytes()).hexdigest()==digest
    result={'packages':len(packages),'authored_evaluation_cases':len(packages)*4,'categories':dict(categories),'behavioral_evaluations_run':0,'status':'structural-validation-passed'}
    print(json.dumps(result,indent=2))
    return result
if __name__=='__main__':main()
