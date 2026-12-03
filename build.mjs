import {build} from 'esbuild';
import {mkdir,copyFile,cp,readFile,writeFile} from 'node:fs/promises';
await mkdir('dist',{recursive:true});
await cp('public','dist',{recursive:true});
await build({entryPoints:['src/app.js'],bundle:true,minify:true,outfile:'dist/app.js',target:['es2020'],legalComments:'eof'});
await copyFile('src/style.css','dist/style.css');
await copyFile('src/config.js','dist/config.js');
await copyFile('src/index.html','dist/index.html');
console.log('Site compilado em dist/');
