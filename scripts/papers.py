"""Regenerate the LaTeX bibliography from the website’s publication records."""
from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
papers = json.loads((root/'src/data/publications.json').read_text())
def tex(s):
    return ''.join({'&':r'\&','%':r'\%','#':r'\#','_':r'\_', '$':r'\$'}.get(c,c) for c in s)
with (root/'cv/papers.tex').open('w') as out:
    for kind,heading in [('Journal article','Journal articles'),('Preprint','Preprints'),('Conference abstract','Conference abstracts')]:
        print(r'\sectiontitle{'+heading+'}', file=out)
        for p in sorted(papers,key=lambda p:-p['year']):
            if kind!=p['type']: continue
            names=[]
            for i,name in enumerate(p['authors']):
                a=r'\textbf{Rom Gutman}' if name=='Rom Gutman' else tex(name)
                if p.get('equal') and i<2: a+='*'
                names.append(a)
            venue=tex(p['venue']+' · '+p['details'])
            preprint=p.get('extra',{}).get('Preprint')
            if preprint:
                venue+=r' · \href{'+preprint+r'}{arXiv preprint}'
            fields=[str(p['year']),p['url'],tex(p['title']),', '.join(names),venue]
            print(r'\pub' + ''.join('{'+f+'}' for f in fields),file=out)
