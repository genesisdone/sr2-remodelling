"""Ward: drawn stainless steel beaker with a pressed spout and pressed volume lines. Millimetres, origin in the middle of the foot, spout toward +x as in the game.
Outer size from the game mesh; rolled rim, spout and lines from the photographed Sampling Systems A866-2000 and Polar Ware beakers."""
exec(compile((K/"steel_file.py").read_text(encoding="utf8"),"steel_file.py","exec"))
exec(compile((K/"vessel.py").read_text(encoding="utf8"),"vessel.py","exec"))
PROF=[(20,2.7,0),(56,1.7,1),(63.5,0,3),(72.6,2.4,1),(76.6,10,3),(75.2,78,1),(76.2,126,3),(77.7,152.4,2),(81.2,154,1),(82,155.8,3),(80.3,159.5,1),(78.6,160,3),(77.3,159.3,0),(75.9,152.4,3),(74.9,126,2),(74.2,78,1),(75.6,10.6,3),(71.9,3.7,1),(68.2,2.2,0),(20,3.75,0)]
def model():
 g=Vessel(PROF,spout=dict(reach=17.5,half=27,drop=1.2,z0=126,pow=1.6,wall=77.7,thin=.6))
 with part('cup'):g.skin('wall','steel',1.3)
