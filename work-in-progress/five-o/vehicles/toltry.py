"""python toltry.py NAME a b c : writes the far levels' size error into model.json"""
import json,sys
p=f'{sys.argv[1]}/R1/model.json';m=json.load(open(p,encoding='utf8'));m['tolerance'][1:]=map(float,sys.argv[2:5]);json.dump(m,open(p,'w',encoding='utf8'),indent=1)
