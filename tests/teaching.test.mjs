import test from 'node:test';
import assert from 'node:assert/strict';
import {existsSync} from 'node:fs';
import {modules} from '../src/curriculum.js';
import {teaching} from '../src/teaching.js';
import {lessonContent} from '../src/lesson-reader.js';
test('every specific lesson has authored teaching, worked example, map and retrieval feedback',()=>{
 const keys=[];
 for(const m of modules)for(const [i,l] of m.lessons.entries()){
  const key=m.id+'-'+i,t=teaching[key];keys.push(key);assert(t,key);
  for(const field of ['definition','mechanism','example','distinction','question','answer'])assert(t[field]?.trim(),key+': '+field);
  assert.equal(t.nodes.length,4,key);assert.equal(new Set(t.nodes).size,4,key);
  const html=lessonContent(m,i);assert(!html.includes('undefined'),key);
  for(const id of ['definition','mechanism','worked-example','mindmap','distinction','recall'])assert(html.includes('id="'+id+'"'),key+': '+id);
  const image=html.match(/src="(assets\/[^"]+)"/)[1];assert(existsSync('public/'+image),image);
 }
 assert.equal(keys.length,68);assert.deepEqual(Object.keys(teaching).sort(),keys.sort());
});
test('MRP teaches gross to net requirements and release date, not only its acronym',()=>{
 const t=teaching['03-5'];assert(t.mechanism.includes('lista de materiais'));assert(t.example.includes('120'));assert(t.example.includes('semana 3'));assert(t.distinction.includes('MRP II'));assert(t.distinction.includes('JIT'));
});
