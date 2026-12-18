const fs=require('fs'),assert=require('assert')
let html=fs.readFileSync('冬日南行.html','utf8'),js=html.split('<script>')[1].split('</script>')[0]
let big={},nav={},app={},preview={},memo={},innerWidth=1100,localStorage={setItem(){},getItem(){}},document={querySelector(){return this},getElementById(){return {}}}
eval(js+`
for(let i=0;i<9;i++)for(let j=0;j<3;j++){go(i);change(j);assert(info(i)[0].startsWith(cities[i]));assert(app.innerHTML.includes(info(i)[1]));assert(preview.src.length>100000);assert(!app.innerHTML.includes('undefined'))}
state.notes[3]='abc';page=1;render();assert(app.innerHTML.split('class="entry"').length===10);page=2;state.checks[0]=true;render();assert(app.innerHTML.includes('1 / 8'));console.log('OK')`)
