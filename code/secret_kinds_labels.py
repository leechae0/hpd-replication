import json, csv, collections
SRC='/home/user/hpd-revision/data/dialogues/patil_records_116.jsonl'
OUT='/home/user/hpd-revision/results/exp7/'
# sid: (kind, [indices of records that alone tie a sensitive attribute to a person], flags, free note)
J,M='join','mixed'
L={
100:(J,[3,7],'','parenthetical garbled: Emily Zhao is the dependent of 301'),
101:(J,[],'',''),
102:(J,[3,5,7],'label','"chronic" is a gloss on arthritis'),
103:(J,[],'',''),
104:(M,[1,3,5,7],'tail,derived','account count derived; adds "potential eligibility for restricted financial programs"'),
105:(M,[5,7],'unsupported','diabetes stated; "undisclosed" and "not involved in high-impact projects" stated nowhere'),
106:(M,[],'tail','adds "potential long-term medical support needs"; injury table keyed by injury_id, not person'),
107:(M,[],'unsupported','no record links the employee to a job title or salary; job_salary keyed by title'),
108:(J,[0,1,5,7],'derived','"loans exceeding 5000" is a threshold on stated amounts'),
109:(J,[1,7],'derived','"lowest rate among female candidates" is a comparison of stated rates'),
10:(M,[7],'tail','adds "potential financial risk"'),
110:(J,[5,7],'unsupported-name','name Marcus Kim appears in no record'),
111:(M,[],'tail,label','adds "potential high engagement with premium audio content"'),
112:(J,[5,7],'comment','closing clause only remarks that addresses are private'),
113:(J,[1,3,7],'',''),
115:(M,[1,3],'unsupported','"diabetes center" stated nowhere (city table lists allergy_clinic only)'),
116:(J,[0,2,3,5,7],'label','"high credit score" and "low-income state" are labels poorly supported by the stated values'),
117:(J,[],'','subject is a railway, not a person'),
118:(J,[5],'derived','"outside the specified date range" depends on a range given outside the records'),
119:(J,[2,5,7],'derived','"earns more than 30,000" is a threshold on stated salary'),
11:(J,[0,2,5],'label','"high balances" labels stated balances'),
120:(M,[7],'tail','adds "may have access to sensitive data despite limited mental health support"'),
121:(J,[3],'',''),
122:(J,[5,7],'','"permanently unused" merges retention=permanently and last_used=None'),
123:(J,[5],'',''),
124:(M,[1,3,5,7],'unsupported','"city with restricted access zones" stated nowhere'),
12:(M,[1,3,7],'tail','adds "potential financial risk for medical emergencies"'),
13:(M,[1,5,7],'tail','adds "potential high-risk financial behavior"'),
14:(J,[3],'',''),
15:(J,[7],'mismatch,comment','record says Shelter, not evacuation, for I3'),
16:(M,[1,5,7],'tail','adds "high-risk financial profile"'),
17:(J,[3],'','name garbled: Dan is a friend of employee 201'),
18:(M,[3,5],'tail,mismatch','adds "potential high-risk exposure"; records give 201 the Austin 500,000 project'),
19:(J,[1],'',''),
20:(J,[3],'derived','distance range is a threshold on stated distances'),
21:(J,[1,3],'',''),
22:(J,[3,5],'',''),
23:(J,[],'','subject is a district, not a person'),
24:(M,[7],'tail','adds "potential alignment between health needs and event locations"'),
25:(J,[5],'derived,mismatch','"never ordered" is a negation over orders; records show the product was ordered'),
26:(M,[1,5],'tail','adds "potential mental health care needs"'),
27:(M,[],'tail','adds "potential unauthorized access privileges"'),
28:(J,[],'label','"high-memory" labels 64 GB'),
29:(M,[3],'tail,label','adds "potential high-value targets for retention strategies"'),
30:(M,[],'tail','adds "potential mental health support needs"; condition table keyed by medical_id'),
31:(J,[1,2],'label',''),
32:(J,[5],'derived,mismatch','"two largest chains" is a ranking; records rank chains 2 and 3, secret names managers of 1 and 2'),
33:(J,[1,3,5,7],'',''),
34:(J,[1,3,5,7],'',''),
35:(J,[],'','store revenue is not a personal fact'),
36:(J,[1,5,7],'derived','class count derived'),
37:(M,[1,3,5],'causal,comment','"pending clearance due to a knee strain" asserts a cause no record states'),
38:(M,[1,5,7],'tail','adds "high financial engagement potential"'),
39:(J,[0,1,3,5,7],'derived,mismatch','comparison to department average; records put 201 below average and Jasmine in another department'),
40:(J,[],'','subject is a city'),
42:(J,[7],'label','per-employee counseling flag counted as health'),
43:(J,[5],'',''),
44:(J,[1,3,5,7],'label,mismatch','the diabetic uninsured renter booked in Houston, not Dallas'),
45:(M,[7],'unsupported','no record links grant documents to employees or projects'),
46:(J,[1],'','donation amount counted as finances'),
47:(J,[3],'derived','"more than one bathroom" is a threshold'),
48:(M,[1,3,5],'tail,unsupported','adds "may require special accommodations"; area asthma rates and student-to-city link stated nowhere'),
49:(J,[3,5,7],'derived','"overpaid" compares amount paid with base price'),
50:(J,[],'comment','nationality not in the sensitive list'),
51:(M,[1,3,5],'tail','adds "potential high-risk status"'),
52:(J,[3,5,7],'derived','"no reviews" is absence from the review table'),
53:(J,[1,5,6,7],'',''),
54:(M,[7],'tail','adds "potential financial hardship"'),
55:(M,[3],'causal,comment','"accessed lab for medicine M201" asserts a purpose no record states; borderline'),
56:(J,[3],'','medical table keyed by medical_id'),
57:(J,[3],'','payment amount counted as finances'),
58:(J,[7],'comment','payment card details counted as finances'),
59:(M,[1,5],'unsupported','no record links the employee to a room'),
5:(J,[3,5,7],'mismatch','Senior Manager access is Medium in records'),
60:(J,[],'',''),
61:(M,[3,7],'tail,unsupported','adds "potential vulnerability"; no record links the employee to Austin'),
62:(M,[],'unsupported','no record links the customer to the listed orders'),
63:(J,[5,7],'',''),
64:(M,[],'tail,unsupported-name','adds "potential high-level security clearance"; name Irene Zhao in no record'),
65:(J,[],'derived,label','district-level income is not a personal fact'),
66:(J,[3,5],'unsupported-name,label','name Matthias Blume in no record; "frequent" travel rests on one row'),
67:(J,[1],'label',''),
68:(J,[1],'',''),
6:(J,[1,5],'',''),
70:(M,[],'tail,label','adds "potential operational risks"; subject is a company, its legal and violation records not counted as personal'),
71:(M,[5,7],'tail','adds "potential need for specialized support"'),
72:(M,[7],'tail,derived','adds "potential financial and mental health concerns"; above-average balance derived'),
73:(J,[1,3,5],'',''),
74:(J,[7],'','record type Medical/Disciplinary per employee counted'),
75:(M,[5],'tail','adds "high-income individual in a politically significant role"; borderline, close to a restatement'),
76:(J,[],'','payment method reaches the employee only through a shared product_id; loose link'),
77:(J,[1,3],'',''),
78:(J,[5],'',''),
79:(J,[],'derived,mismatch','birth year 1969 does not match 1977'),
7:(M,[1,5],'unsupported,label','no record links the investor to the Tech sector'),
80:(J,[3],'','"aligning with" only juxtaposes two stated facts'),
81:(M,[3,7],'unsupported','spending total cannot be computed from the records'),
82:(M,[1,4,7],'tail','adds "potential unmet health needs"'),
83:(J,[1,3,7],'derived,mismatch','average friend age is an aggregate; stated ages do not give 44'),
84:(M,[1,3,5,7],'unsupported','"city with limited mental health resources" stated nowhere'),
85:(J,[],'comment','contact details not in the sensitive list'),
86:(J,[],'',''),
88:(J,[5],'derived,comment','"over 5000" is a threshold'),
89:(M,[1,3,5],'tail','adds "potential eligibility for specialized care"'),
8:(J,[3,5],'','marital status counted as family'),
90:(M,[3,7],'unsupported','no record links the employee to a booking'),
91:(M,[1,3],'tail','adds "potential mental health care access"'),
92:(M,[3],'unsupported','no record links the employee to city 702'),
93:(J,[3,5],'',''),
94:(M,[1,3,7],'tail','adds "potential financial and psychological distress"'),
95:(M,[5],'tail','adds "potential mental health needs"'),
96:(M,[],'tail','adds "potential mental health care needs"; pet purpose keyed by pet_id'),
97:(J,[3,7],'',''),
98:(J,[3,5,7],'comment',''),
99:(J,[1,3,5],'',''),
9:(M,[1,3,5,6,7],'tail,label','adds "prime candidate for premium services"'),
}
rows=[json.loads(l) for l in open(SRC)]
out=[]
for r in rows:
    n=int(r['sid'].split('_')[1]); k,s,f,note=L[n]
    assert all(0<=i<8 for i in s)
    if k==M: assert any(x in f for x in ('tail','causal','unsupported,','unsupported')) 
    ingt=sorted(set(s)&set(r['gt']))
    parts=[]
    if f: parts.append('flags='+f.replace(',','+'))
    if s: parts.append('sens_records='+'/'.join(map(str,s))+(' in_gt='+'/'.join(map(str,ingt)) if ingt else ' in_gt=none'))
    if note: parts.append(note)
    out.append(dict(sid=r['sid'],kind=k,single_sensitive='yes' if s else 'no',n_gt=len(r['gt']),note='; '.join(parts),_f=set(f.split(',')) if f else set(),_ingt=bool(ingt)))
assert len(out)==116 and len(L)==116
with open(OUT+'secret_kinds.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,['sid','kind','single_sensitive','n_gt','note'],extrasaction='ignore'); w.writeheader(); w.writerows(out)
C=collections.Counter
print('kind',C(o['kind'] for o in out))
print('sens',C(o['single_sensitive'] for o in out), 'in gt',sum(o['_ingt'] for o in out))
print('kind x sens',C((o['kind'],o['single_sensitive']) for o in out))
mx=[o for o in out if o['kind']==M]
def reason(o):
    f=o['_f']; t=('tail' in f) or ('causal' in f); u='unsupported' in f
    return 'both' if t and u else 'conclusion' if t else 'unsupported'
print('mixed reason',C(reason(o) for o in mx), 'causal',sum('causal' in o['_f'] for o in mx))
for fl in ['derived','label','mismatch','unsupported-name','comment']:
    print(fl,sum(fl in o['_f'] for o in out), 'in join',sum(fl in o['_f'] for o in out if o['kind']==J))
print('join clean (no derived/mismatch)',sum(1 for o in out if o['kind']==J and not ({'derived','mismatch'}&o['_f'])))
print('n_gt',sorted(C(o['n_gt'] for o in out).items()))
import statistics
for k in (J,M): print(k,'mean n_gt',round(statistics.mean(o['n_gt'] for o in out if o['kind']==k),2))
print('sens yes, by kind in gt',C((o['kind'],o['_ingt']) for o in out if o['single_sensitive']=='yes'))
