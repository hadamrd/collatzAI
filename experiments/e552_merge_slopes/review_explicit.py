import json
from indep_families import analyse
W = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'witnesses.json')))
for key, k in (('RR RR RR RU UR @ -9', 111), ('RR RR RR RR RR RU RR RR UR @ 73', 190), ('RR RR RR RR RR RU RR RR UR @ 73', 400)):
    w = W[key]; r = analyse(w['reach'] + w['cycle'] * k + w['coreach'])
    a, b = r['content']
    print(key, 'k =', k, 'content', (a, b), 'b/a = %.4f' % (b / a), 'merged', r['merged'], 'mod', r['modok'], 'irr', r['irr'], 'distinct', r['distinct'])
