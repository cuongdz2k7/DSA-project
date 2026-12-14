import zipfile
z=zipfile.ZipFile('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/presentation.pptx')
print([x for x in z.namelist() if 'font' in x.lower()][:30])
for x in z.namelist():
 if x.endswith('presentation.xml'):
  print(z.read(x)[:1000])
