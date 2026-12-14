p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/.build/math-renderer/render.mjs'
s=open(p,encoding='utf-8-sig').read()
s=s.replace(r'/<svg\\b[\\s\\S]*?<\\/svg>/',r'/<svg\b[\s\S]*?<\/svg>/')
s=s.replace(" svg=svg.replace(/currentColor/g,'#000000').replace(/style=\"[^\"]*\"/g,'');", " const style=svg.match(/style=\"vertical-align:\\s*([^;]+)\"/)?.[1]||'0ex';\n svg=svg.replace(/currentColor/g,'#000000').replace(/style=\"[^\"]*\"/g,'');")
s=s.replace(" const style=svg.match(/style=\"vertical-align:\\s*([^;]+)\"/)?.[1]||'0ex';\n let baselineFromTopPt;", " let baselineFromTopPt;")
s=s.replace("+'\\\\n'", "+'\\n'")
open(p,'w',encoding='utf-8').write(s)
