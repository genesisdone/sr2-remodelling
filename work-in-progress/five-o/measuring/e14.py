from pathlib import Path
R=Path('@TOOL@')
def ed(f,pairs):
 p=R/f;b=p.read_bytes().decode('utf8');cr='\r\n' in b;s=b.replace('\r\n','\n')
 for a,c in pairs:
  assert s.count(a)==1,(f,s.count(a),a[:70]);s=s.replace(a,c)
 p.write_bytes((s.replace('\n','\r\n') if cr else s).encode('utf8'))
ed('checks/pose_check.py',[(""" M=Path(a[0]);z=np.load(get('--shape'));T=z['T'].astype(float);names=np.array([re.sub(r'~.*','',str(n)) for n in z['N']]);D=json.loads((M/'drawings.json').read_text(encoding='utf8'))""",""" M=Path(a[0])
 if get('--shape'):z=np.load(get('--shape'));T,N=z['T'].astype(float),z['N']
 else: # the finished model
  from assembly_check import named
  T,N=named(M) or sys.exit('no finished model to compare: export it, or give --shape')
 names=np.array([re.sub(r'~.*','',str(n)) for n in N]);D=json.loads((M/'drawings.json').read_text(encoding='utf8'))"""),
("pose_check.py MODEL [--shape F.npz]","pose_check.py MODEL [--shape F.npz: grey triangles, else the finished model]")])
ed('remaster.py',[(""" J.append(('texture runs','paint_check.py',[f],""",""" J.append(('outline','pose_check.py',[f],"every part lies on its photo's outline when it is seen through the photo's own camera"))
 J.append(('texture runs','paint_check.py',[f],""")])
ed('guide/checks.md',[("| texture runs | a part has no finish","| outline | a part, turned until it is seen the way its shop photo was taken, overlaps the outline in the photo by less than 0.92 | in `match`: `pose_photos` (all pictures of this part alone, from different sides; one must reach 0.92, every one 0.85), `pose_pieces` (`!name` leaves a piece out), `pose_leave` (areas of the photo to ignore) and `pose_least`, both with `pose_why`, `pose_from` (`[where the camera looks, up in the photo]`: give it whenever front and back have the same outline, or the part is judged the wrong way round and passes), `pose_skip` with the reason. Pictures in `proof/pose`: look at them, an overlap says nothing about what lies inside the outline |\n| texture runs | a part has no finish"),
("`paint` (`on`, `px`, `what`, `tol`, `light`), one entry per material","`paint` (`on`, `px`, `what`, `shine`, `tol`, `light`, `white`, `tinted`), one entry per material")])
ed('guide/plan.md',[("`python checks/size_check.py` without a model explains every field.\n","""`python checks/size_check.py` without a model explains every field.

   Where such pages are found: the maker's own parts site (product pages with large clean pictures, by part number), online workshop manuals (drawings, torques, wear limits), maker's data sheets as PDF (their drawing page), rebuild-parts catalogues (length, diameter, bolt circle). Standard parts carry a size with them: a bolt torque in the manual gives the bolt, a pipe thread or a hexagon across its flats (`span`: `flats`) has one size in its standard. So a photo that shows an M6 hole or a 13 mm hexagon can be scaled by it.

   Make sure the page and the photo show YOUR version of the part. Makers change a part under the same name: check the year, the engine and the superseded numbers, and find one photo of it mounted. A fuel pressure sensor was built after a clean shop photo of the type used five years earlier, and had to be made again.

   A small, blurred or dark photo is refused. Look the part up by its number and take the large pictures of its product page. When nothing better exists, `only_photo` says why and names three places searched.
""")])
ed('guide/paint.md',[("and if the whole photo is washed out or tinted, say so in `light`.\n","""and if the whole photo is washed out or tinted, say so in `light`.

**Say how it shines** (`shine`): `mirror metal`, `bright metal`, `satin metal`, `dull metal`, `gloss`, `half gloss` or `matt`. What gleams on the photo has to gleam on the model. The check looks at it in a photographer's tent, with bright walls and dark gaps to mirror, and wants real highlights beside real darks; roughness and metalness have to fit too. Bare steel, zinc and aluminium are not matched to the color of the photo, because polished metal shows the color of the room: keep the metal's own light base color and let shine, scratches and dirt vary. Metals with a color of their own (brass, copper, yellow zinc) get `"tinted": true` and are matched. `"white": true` is for things that really are white.
""")])
ed('SKILL.md',[("- **Nothing looks new** unless","- **Shiny metal reads as shiny metal.** Say for every material how it shines on its photo. Bright metal keeps its light base color, low roughness and full metalness; only shine and dirt vary. Grey paint is not metal.\n- **Sharp photos of the right part.** No small, blurred or dark picture unless three places were searched and nothing better exists, and never the part of another year or version.\n- **Look at every part through its photo's own camera.** The outline check turns the part until it lies on the photo. What is off gets fixed before painting.\n- **Nothing looks new** unless")])
