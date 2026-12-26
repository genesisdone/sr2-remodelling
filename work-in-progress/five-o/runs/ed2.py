exec(open('@TEMP@/ed1.py',encoding='utf8').read().split("ed(V+'partfin.py'")[0])
ed(V+'partfin.py',("(1+.03*t+.10*fan)","(1+.03*t+.26*fan)"),("(rough+.025*t-.05*fan)*on","(rough+.025*t-.08*fan)*on"))
ed(V+'partfin/V8Drive.py',("R,(214,216,217),.20,turn","R,(200,202,203),.20,turn"),("f,R,(206,208,208),.22","f,R,(198,200,200),.22"))
ed(X+'kit/partshot.py',("_card=_ramp(_half(_x.outputs[2]),[(0,.0),(.78,.0),(.95,.42),(1,.5)])","_d=_N('VectorMath',operation='DOT_PRODUCT');_d.inputs[1].default_value=(-.30,.34,.89);_W.links.new(_m.outputs[0],_d.inputs[0]);_card=_ramp(_half(_d.outputs['Value']),[(0,.0),(.84,.0),(.93,.22),(.975,.6),(1,.75)])"))
