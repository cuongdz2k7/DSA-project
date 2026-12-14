/* Independent algorithm fixture. Reference PNG was not present at authoring time.
   Edge source: user's approved A–I edge list. No gender is assigned. */
(function(root){'use strict';
const ids='ABCDEFGHI'.split('');
const adjacency={A:['B','C','D'],B:['E'],C:['B','I'],D:['F'],E:['H'],F:['E','G'],G:['D'],H:[],I:[]};
const positions={A:[85,275],B:[295,125],C:[295,430],D:[565,290],E:[535,100],F:[790,185],G:[840,440],H:[810,40],I:[555,475]};
const edges=ids.flatMap(a=>adjacency[a].map(b=>[a,b]));
// The DFS fixture is an abstract graph, not the genealogy fixture. Gender is
// intentionally unknown and shown as such rather than being inferred.
const gender=Object.fromEntries(ids.map(id=>[id,'UNKNOWN']));
const data={ids,adjacency,positions,edges,gender};
if(typeof module!=='undefined')module.exports=data;else root.DFSData=data;
})(typeof window==='undefined'?globalThis:window);
