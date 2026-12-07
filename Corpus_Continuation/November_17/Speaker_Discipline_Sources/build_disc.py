import csv,re,sys,collections
S=sys.argv[1]; out=sys.argv[2]
rows=list(csv.DictReader(open('Speaker_Affiliations.csv')))
G={'P':'Physical/nuclear','C':'Climate','B':'Biological/ecological','I':'Interdisciplinary','O':'Other field','Z':'Non-science field','N':'Field not stated'}
R={'A':'Academic/researcher','E':'Engineer/technical practitioner','H':'Physician/health','S':'Science communicator','G':'Official/regulator','X':'Industry/executive','V':'Advocate/activist','J':'Host/journalist/presenter','L':'Politician','T':'Student','U':'Unidentified','K':'Professional body','Y':'Policy analyst/think tank','W':'Legal professional'}
C={'v':'Verified profile','s':'Field stated','r':'Field implied by role','x':'External profile','':'Not applicable'}
# External profiles (confidence x): row|speaker|profile_url|video_link|degree_or_role|verified_on[|person_key]
PROF={}
for l in open(S+'/profiles.psv'):
    if l.strip() and not l.startswith('#'):
        f=l.rstrip('\n').split('|'); PROF[(int(f[0]),f[1])]=f[2:]
dec={}
for l in open(S+'/disc_dec.txt'):
    p=l.rstrip('\n').split(' ',4)
    dec[int(p[0])]=p[1:]
split=collections.defaultdict(list)
for l in open(S+'/disc_split.txt'):
    i,n,d=l.rstrip('\n').split('|'); split[int(i)].append((n,d.split(' ',3)))
SEC={73:'Biological/ecological',209:'Biological/ecological',238:'Other field',522:'Politician (role)'}
REV=set()  # SP014 (Adi Paterson) confirmed 6 Dec 2026: PhD materials engineering, University of Cape Town; ANSTO CEO 2009-2020 (https://uow.edu.au/media/2017/ansto-chief-honoured-for-contribution-to-australian-science-and-engineering.php)
def norm(n):
    n=re.sub(r"\(.*?\)","",n); n=re.sub(r"^(Dr|Professor|Prof|Mr|Ms|Commissioner|Governor|Ambassador)\.? ","",n.strip())
    return n.strip().lower()
ALIAS={'katy huff':'SP006','katherine huff':'SP006','katie huff':'SP006','mark jacobson':'SP011','tyler folse':'SP001','tyler f':'SP001','m. v. ramana':'SP015','ramana':'SP015','adi paterson':'SP014','tim gregory':'SP005','edwin lyman':'lyman','ed lyman':'lyman','ian plimer':'plimer','gordon edwards':'edwards','chris keefer':'keefer','zion lights':'zion','diane cameron':'cameron','bill magwood':'magwood','maria korsnick':'korsnick','mike franovich':'franovich','doug true':'true','mark nelson':'nelson','aditi verma':'verma','mike laufer':'laufer','aidan morrison':'morrison','r. scott kemp':'kemp','paul dorfman':'dorfman','lorraine rekmans':'rekmans','anil kakodkar':'kakodkar','adam stein':'stein','michelle stein':'mstein','rosie barnes':'barnes','arjun makhijani':'makhijani'}
out_rows=[]
for i,r in enumerate(rows):
    items=split[i] if i in split else [(r['speaker'],dec.get(i,['N','U'] if True else None))]
    if i not in dec and i not in split:
        sp=r['speaker'].lower()
        items=[(r['speaker'],['N','J' if re.search('narrator|presenter|host|reporter',sp) else 'U'])]
    for name,d in items:
        g,ro=d[0],d[1]; rest=' '.join(d[2:]).split(' ',1); c=rest[0] if rest[0] in ('v','s','r','x') else ''; note=(rest[1] if len(rest)>1 else '') if c else ' '.join(d[2:])
        sp=re.search(r'SP0\d\d',note)
        basis={'v':'Earlier verified profile '+(sp.group(0) if sp else ''),'s':'Captions or on-screen introduction','r':'Captions or on-screen introduction (role)','x':'External profile linked to the video','':'Captions; no field stated'}[c]
        key=sp.group(0) if (sp and c=='v') else None
        nn=norm(name)
        if not key:
            unnamed=re.match(r'(unnamed|unidentified|host|two |moderators|committee|orn|keepers|chair|bloomberg|cnbc)',nn)
            key=ALIAS.get(nn) or (f'row{i}:{nn}' if unnamed or not nn or len(nn.split())<2 else nn)
        pr=(PROF.get((i,name),[])+['']*5)[:5]
        if pr[4]: key=pr[4]  # same person across videos (profiles.psv column 7)
        if c=='x' and not (pr[0] and pr[1]): sys.exit(f'row {i} {name}: confidence x needs profile_url and video_link in profiles.psv')
        o=dict(r); o['speaker_entry']=name
        o.update(profile_url=pr[0],video_link=pr[1],degree_or_role=pr[2],verified_on=pr[3])
        if g=='O' and re.search(r'(?i)\b(law|legal|counsel|philosoph|ethics|history)\b',note): g='Z'  # field stated but not a science
        o.update(discipline_group=G[g],secondary_group=SEC.get(i,''),role_type=R[ro],field_evidence=note,evidence_basis=basis,confidence=C[c],needs_review='yes' if (i in REV or 'grouped' in note) else '',person_key=key)
        out_rows.append(o)
# Verified profiles (confidence v) carry their credential URL from speakers_snapshot.json.
import json
SNAP={r[0]:r for r in json.load(open(S+'/../../speakers_snapshot.json'))['values'][1:] if r}
for o in out_rows:
    if o['confidence']=='Verified profile' and not o['profile_url']:
        sn=SNAP[o['person_key']]; o['profile_url']=sn[6]; o['degree_or_role']=o['degree_or_role'] or sn[3]
# canonical_group: one field per person. discipline_group stays the evidence in this video; a person whose field is
# stated or verified in another video takes that field here, with the source record in canonical_basis.
# Name-only links (no matching affiliation in this video) are listed in Speaker_Discipline_Sources/identity_review.csv.
byk=collections.defaultdict(list)
for o in out_rows: byk[o['person_key']].append(o)
for k,os_ in byk.items():
    known={o['discipline_group'] for o in os_ if o['confidence']!='Not applicable'}
    if len(known)>1: sys.exit(f'person {k} has conflicting fields {known}')
    for o in os_:
        if o['confidence']!='Not applicable' or not known:
            o['canonical_group'],o['canonical_basis']=o['discipline_group'],'this video'
        else:
            src=next(x for x in os_ if x['confidence']!='Not applicable')
            o['canonical_group'],o['canonical_basis']=src['discipline_group'],f"same person, field from record {src['shortlist_no']}"
cols=list(rows[0].keys())+['speaker_entry','discipline_group','secondary_group','role_type','field_evidence','evidence_basis','confidence','needs_review','person_key','profile_url','video_link','degree_or_role','verified_on','canonical_group','canonical_basis']
w=csv.DictWriter(open(out,'w',newline=''),fieldnames=cols,lineterminator='\n'); w.writeheader(); w.writerows(out_rows)
print(len(rows),'source rows ->',len(out_rows),'speaker rows')
named=[o for o in out_rows if o['role_type']!='Unidentified']
print('rows by group:',collections.Counter(o['discipline_group'] for o in out_rows))
u={}
for o in out_rows: u.setdefault(o['person_key'],o)
print('unique persons by canonical group:',collections.Counter(o['canonical_group'] for o in u.values()))
sci={}
for o in out_rows:
    if o['discipline_group'] in ('Physical/nuclear','Climate','Biological/ecological','Interdisciplinary'):
        sci.setdefault(o['discipline_group'],{}).setdefault(o['person_key'],set()).add(o['shortlist_no'])
for g,d in sci.items(): print(g,len(d),'persons;',len({x for s in d.values() for x in s}),'records')
