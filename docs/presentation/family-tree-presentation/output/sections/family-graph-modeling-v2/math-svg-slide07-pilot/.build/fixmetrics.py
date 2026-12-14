p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/.build/math-renderer/render.mjs'
s=open(p,encoding='utf-8-sig').read()
s=s.replace("{display:f.role==='DISPLAY_MATH'}",'{display:true}')
s=s.replace("const m=svg.match(/viewBox=\"([^\"]+)\"/); const vb=m[1].trim().split(/[ ,]+/).map(Number); const wEx=vb[2]/1000,hEx=vb[3]/1000;", "const m=svg.match(/viewBox=\"([^\"]+)\"/); const vb=m[1].trim().split(/[ ,]+/).map(Number); const wm=svg.match(/width=\"([0-9.]+)ex\"/),hm=svg.match(/height=\"([0-9.]+)ex\"/); const wEx=Number(wm[1]),hEx=Number(hm[1]);")
s=s.replace("baselineFromTopPt=(vb[3]+vb[1]+depth*1000)/1000*scale;", "baselineFromTopPt=(hEx-depth)*scale;")
s=s.replace(" else baselineFromTopPt=heightPt;", " else baselineFromTopPt=(hEx-(parseFloat(style)||0))*scale;")
s=s.replace(" svg=svg.replace(/currentColor/g,'#000000').replace(/style=\"[^\"]*\"/g,'');", " svg=svg.replace(/currentColor/g,'#000000').replace(/style=\"[^\"]*\"/g,'');\n svg=svg.replace(/width=\"[0-9.]+ex\"/,`width=\"${(widthPt/72*96).toFixed(4)}px\"`).replace(/height=\"[0-9.]+ex\"/,`height=\"${(heightPt/72*96).toFixed(4)}px\"`);")
open(p,'w',encoding='utf-8').write(s)
