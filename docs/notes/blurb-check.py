import json,glob,re,sys
bad=[]
for f in sorted(glob.glob('data/groups/*.json')):
    d=json.load(open(f))
    for c in d['categories']:
        cards=sum(len(b.get('picks',[])) for b in c['branches'])
        bl=c.get('blurb') or ''
        probs=[]
        if re.search(r'\d\.\d',bl): probs.append('score in blurb')
        if re.search(r'\bnone answered\b|\bunanswered\b|\bempty\b|\bnothing yet\b',bl,re.I): probs.append('emptiness claim')
        m=re.search(r'\b(one|two|three|four|five)\s+answered\b',bl,re.I)
        if m: probs.append('answered-count claim')
        if re.search(r'\d+\s+branches',bl): probs.append('branch count in blurb')
        # gate-level staleness: gate text claiming nothing while a card exists
        for b in c['branches']:
            g=(b.get('gate') or '')
            if b.get('picks') and re.search(r'none yet|nothing yet|no card',g,re.I):
                probs.append('branch gate stale: '+b['slug'])
        if probs: bad.append((f.split('/')[-1],c['slug'],cards,probs))
for f,s,cards,p in bad: print(f'{f:24} {s:26} cards={cards} {p}')
print('blurb/gate failures:',len(bad))
sys.exit(1 if bad else 0)
