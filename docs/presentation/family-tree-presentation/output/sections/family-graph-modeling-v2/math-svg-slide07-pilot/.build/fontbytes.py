import zipfile
b=zipfile.ZipFile('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/presentation.pptx').read('ppt/fonts/Roboto-regular.fntdata')
print(len(b),b[:40].hex(),b[-16:].hex())
