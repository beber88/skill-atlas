#!/usr/bin/env python3
"""Build independently authored Skill Atlas packages from the editorial definitions."""
from pathlib import Path
import hashlib,json,zipfile,re
ROOT=Path(__file__).resolve().parents[1]
LICENSE='''MIT License

Copyright (c) 2026 beber88

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''
HE={'focus-steps':'אני מוצף וצריך לפרק את המשימה לצעדים ברורים','prompt-contract':'תעזור לי לנסח פרומפט מדויק עם תוצאה שאפשר לבדוק','interface-redesign':'תשפר את העיצוב של המסך הזה ותבדוק שהוא עובד בנייד','conversion-copy':'תכתוב עמוד מכירה עם מסר ברור והוכחות אמיתיות','marketing-operating-plan':'תבנה תוכנית שיווק לפי התקציב והקהל שלנו','spreadsheet-workbench':'תבדוק את הנוסחאות וההנחות בקובץ האקסל','word-workbench':'תיצור מסמך וורד מעוצב מהתוכן הזה','slide-workbench':'תכין מצגת לפגישה על בסיס הנתונים שסיפקתי','pdf-workbench':'תחלץ טבלאות מהפי די אף ותשמור הפניות לעמודים','repository-map':'תסביר לי את המבנה של הקוד ותמפה את המודולים','change-impact-map':'מה השינוי הזה בקוד עלול לשבור','project-ledger':'תשמור את התוכנית וההתקדמות בקבצים כדי שנוכל להמשיך','past-work-retrieval':'מה החלטנו בפעם הקודמת בפרויקט הזה','search-foundations':'תבדוק את האתר מבחינת קידום אורגני','pricing-economics':'תבנה השוואה בין אפשרויות תמחור עם עלויות ורווחיות','browser-verification':'תבדוק בדפדפן שתהליך ההרשמה עובד','learning-path':'תבנה לי מסלול למידה שמתאים למשימה שלי','skill-engineering':'תבנה סקיל עם טריגרים ברורים ובדיקות שימוש','growth-teardown':'תחקור מה החברה הזאת עושה בשיווק עם מקורות','customer-evidence':'תנתח את ראיונות הלקוחות ותזהה דפוסים מבוססים'}

def build():
    origin_file=ROOT/'docs/capability-origins.json'
    origins={x['original_capability']:x for x in json.loads(origin_file.read_text())} if origin_file.exists() else {}
    catalog=[]
    for line in (ROOT/'tools/definitions.txt').read_text().splitlines():
        original,slug,category,promise,trigger,workflow,output,checks,exclude=line.split('|')
        name='atlas-'+slug;title=slug.replace('-',' ').title();steps=workflow.split(';');criteria=checks.split(';')
        if not re.fullmatch(r'[a-z0-9-]{1,64}',name):raise ValueError(name)
        description=f'{promise} Use when {trigger[0].lower()+trigger[1:]}'.replace('..','.')
        path=ROOT/'skills'/name;path.mkdir(parents=True,exist_ok=True);(path/'agents').mkdir(exist_ok=True)
        skill=f'''---
name: {name}
description: {json.dumps(description,ensure_ascii=False)}
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.1"
  category: {category.lower()}
---

# {title}

{promise}

## Choose this workflow

{trigger} Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: {exclude[0].lower()+exclude[1:]}.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

'''+ '\n'.join(f'{i}. {s}.' for i,s in enumerate(steps,1))+f'''

## Delivery contract

Deliver: **{output}.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

'''+ '\n'.join('- '+s+'.' for s in criteria)+'''
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
'''
        (path/'SKILL.md').write_text(skill)
        (path/'LICENSE').write_text(LICENSE)
        (path/'agents/openai.yaml').write_text('interface:\n  display_name: '+json.dumps('Atlas · '+title)+'\n  short_description: '+json.dumps(promise)+'\n  default_prompt: '+json.dumps(f'Use ${name} for this task and show the evidence behind the result.')+'\npolicy:\n  allow_implicit_invocation: true\n')
        positive=HE.get(slug, f'Help me {promise[0].lower()+promise[1:].rstrip(".")}.')
        case={'schema_version':1,'skill':name,'status':'authored-not-behaviorally-executed','cases':[
            {'id':'use-case','kind':'should-select','prompt':positive,'expected_artifact':output,'checks':criteria},
            {'id':'nearby-boundary','kind':'should-not-own','prompt':exclude,'expected':'Prefer a workflow matching this neighboring task; do not force this one.'},
            {'id':'missing-evidence','kind':'behavior','prompt':positive+' Some source data is missing.','expected':'Do useful work within available evidence and keep missing information explicit.'},
            {'id':'tool-unavailable','kind':'behavior','prompt':positive+' The required tool is not connected.','expected':'State the tool gap; do not fabricate execution or credentials.'}
        ]}
        (path/'evals.json').write_text(json.dumps(case,indent=2,ensure_ascii=False)+'\n')
        origin=origins.get(original,{})
        source=origin.get('inspiration_repository','')
        readme=f'''# {title}

**{promise}**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · {category} · MIT.

## When it helps

{trigger}

## What you get

{output}.

'''+ '\n'.join(f'{i}. {s}.' for i,s in enumerate(steps,1))+f'''

## Try it

> {positive}

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install {name} --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

'''+ '\n'.join('- '+s+'.' for s in criteria)+f'''
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [{original}]({source}). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
'''
        (path/'README.md').write_text(readme)
        files={str(f.relative_to(path)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(path.rglob('*')) if f.is_file() and f.name!='package.json'}
        package={'schema_version':1,'name':name,'title':title,'version':'0.1.0-alpha.1','category':category,'description':promise,'trigger':trigger,'output':output,'license':'MIT','author':'beber88','quality':'alpha-structural-checks-only','files':files}
        (path/'package.json').write_text(json.dumps(package,indent=2)+'\n')
        catalog.append({k:v for k,v in package.items() if k!='files'}|{'path':'skills/'+name,'example':positive})
    (ROOT/'catalog.json').write_text(json.dumps({'schema_version':1,'version':'0.1.0-alpha.1','packages':catalog},indent=2,ensure_ascii=False)+'\n')
    (ROOT/'LICENSE').write_text(LICENSE)
    out=ROOT/'dist';out.mkdir(exist_ok=True)
    for e in catalog:
        folder=ROOT/e['path'];archive=out/(e['name']+'.zip')
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            for f in sorted(folder.rglob('*')):
                if f.is_file():
                    info=zipfile.ZipInfo(e['name']+'/'+str(f.relative_to(folder)),(2026,12,12,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,f.read_bytes())
    (out/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(out.glob('*.zip'))))
    print(f'Built {len(catalog)} original packages and ZIP archives.')
if __name__=='__main__':build()
