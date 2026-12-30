// Run from the repository root. No network or credentials are needed.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const assert=require('node:assert/strict')
const path=require('node:path')
const home=pathToFileURL(path.resolve(__dirname,'../visualizations/index.html')).href
;(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true})
 try{
  for(const width of [1366,375]){
   const page=await browser.newPage({viewport:{width,height:850},offline:true})
   page.setDefaultTimeout(5000)
   const errors=[]
   page.on('pageerror',e=>{errors.push(e.stack);console.error(e.stack)})
   page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())})
   await page.goto(home.replace('index.html','studio.html'))
   await page.waitForSelector('#lablist')
   assert.equal(await page.evaluate(()=>location.hash),'#studio')
   const go=async id=>{await page.goto(home+'#'+id);await page.waitForFunction(id=>location.hash==='#'+id&&document.querySelector('#paper h1')&&(
    id==='studio'?!!document.querySelector('#lablist'):id==='study'?!!document.querySelector('#importfile'):id.startsWith('lab')?studioState.id===+id.slice(3):n===+id&&studioState.id===0
   ),String(id))}
   await page.goto(home+'#paths')
   await page.waitForSelector('.map')
   assert.equal(await page.getAttribute('.tools a[aria-current=page]','href'),'#paths')
   assert.equal(await page.textContent('.tools a[href="#paths"]'),'学习路线')
   assert.equal(await page.locator('.map').count(),6)
   assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('.map')].map(m=>[...m.querySelectorAll('a')].map(a=>+a.hash.slice(1)))),await page.evaluate(()=>paths.map(p=>p[2])))
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1))
   await go('studio')
   assert.equal(await page.locator('#lablist a').count(),115)
   await page.fill('#labQuery','评分')
   assert.equal(await page.locator('#lablist a').count(),1)
   await page.click('#lablist a')
   await page.selectOption('[data-field=score]','absent')
   await page.evaluate(()=>move(count-1))
   assert.equal(await page.textContent('#state pre'),'10')
   await page.click('#language')
   assert.equal(await page.inputValue('[data-field=score]'),'absent')
   assert.equal(await page.textContent('#state pre'),'10')
   await page.click('#language')
   await go('19')
   await page.locator('#src>div').nth(2).locator('.tok',{hasText:/^get$/}).click()
   assert.match(await page.textContent('#lens'),/缺键/)
   await page.locator('#src i').nth(1).click()
   await page.selectOption('#speed','2')
   await page.click('#play')
   await page.waitForFunction(()=>index===1&&!timer)
   assert.match(await page.locator('#src .tok').filter({hasText:/^record$/}).first().getAttribute('title'),/dict/)
   await page.click('#pairToggle')
   assert.match(await page.textContent('#parallel'),/Missing fields/)
   await page.click('#journal summary')
   await page.fill('#journal textarea','<script>no()</script>')
   await page.check('#journal input:first-of-type >> nth=0')
   await page.click('#practicePanel summary')
   await page.click('[data-task=wire]')
   await page.dragAndDrop('#wireName','[data-wire="0"]')
   assert.match(await page.textContent('#judge'),/正确/)
   for(const key of ['sort','flow']){
    await page.click('[data-task='+key+']')
    await page.dragAndDrop('.sortItem >> nth=0','.sortItem >> nth=1')
    await page.evaluate(()=>{for(let i=0;i<roundTask.order.length;i++)reorder(roundTask.order.indexOf(i),i);checkOrder()})
    assert.match(await page.textContent('#judge'),/正确/)
   }
   await page.click('[data-task=fault]')
   for(let i=0;i<7;i++){
    await page.locator('#game .tabs button').nth(i).click()
    await page.evaluate(()=>answerQuiz(1))
    assert.match(await page.textContent('#judge'),/再试/)
   }
   await page.evaluate(()=>answerQuiz(0))
   assert.deepEqual(await page.evaluate(()=>study[19].mistakes),Array.from({length:6},(_,i)=>'fault:'+(i+1)))
   await page.evaluate(()=>{
    load('v');move(1);challenge('step')
    answerQuiz(roundTask.correct===0?1:0)
    move(0);answerQuiz(roundTask.correct)
   })
   assert(await page.evaluate(()=>study[19].mistakes.includes('step:v:1')))
   await page.evaluate(()=>{
    load('s')
    for(const task of ['predict','debug','step']){challenge(task);answerQuiz(roundTask.correct)}
    fillEditor('a = [1]\nb = a\nb.append(2)\nprint(a)');runEdit()
   })
   assert.match(await page.textContent('#editOut'),/\[1, 2\]/)
   assert.equal(await page.evaluate(()=>interpret('data = {"score": None}\nprint("score" in data, data.get("score", 0))')),'True None')
   await page.evaluate(()=>{fillEditor('import os');runEdit()})
   assert.match(await page.textContent('#editOut'),/停止/)
   await go('study')
   assert.match(await page.textContent('#paper'),/<script>no/)
   const receive=page.waitForEvent('download')
   await page.click('button[onclick="exportStudy()"]')
   const file=await receive
   const data=await require('node:fs/promises').readFile(await file.path())
   assert.equal(JSON.parse(data).study[19].star,true)
   assert.equal(JSON.parse(data).format,'pyread-1.2')
   const merge=async row=>page.setInputFiles('#importfile',{
    name:'old.json',mimeType:'application/json',
    buffer:Buffer.from(JSON.stringify({format:'pyread-1.1',study:{19:row},done:[19],last:19}))
   })
   await merge({note:'N'.repeat(8000)})
   await page.waitForFunction(()=>$('savewarn').textContent.includes('8000'))
   assert.equal(await page.evaluate(()=>get(storeKey,{})[19].note),'<script>no()</script>')
   await merge({mistakes:['fault:8']})
   await page.waitForFunction(()=>$('savewarn').textContent.includes('无法'))
   await merge({note:'old note',mistakes:['fault']})
   await page.waitForFunction(()=>$('savewarn').textContent.includes('已合并'))
   assert.equal(await page.evaluate(()=>study[19].note),'<script>no()</script>\n\nold note')
   await page.evaluate(()=>{study={};persist()})
   await page.setInputFiles('#importfile',{name:'study.json',mimeType:'application/json',buffer:data})
   await page.waitForSelector('#savewarn:not(:empty)')
   assert.match(await page.textContent('#savewarn'),/已合并/)
   assert.equal(await page.evaluate(()=>study[19].note),'<script>no()</script>')
   await page.setInputFiles('#importfile',{name:'bad.json',mimeType:'application/json',buffer:Buffer.from('{"format":"bad"}')})
   await page.waitForFunction(()=>$('savewarn').textContent.includes('无法'))
   await page.reload()
   await page.waitForSelector('#importfile',{state:'attached'})
   assert.match(await page.textContent('#paper'),/故障排查/)
   await page.locator('a.cardlink').filter({hasText:'故障排查 · 3'}).click()
   await page.waitForSelector('#game .tabs')
   assert.equal(await page.textContent('#game .tabs .on'),'3')
   await page.evaluate(()=>answerQuiz(0))
   assert(await page.evaluate(()=>!study[19].mistakes.includes('fault:3')&&study[19].mistakes.includes('fault:2')))
   await go('study')
   await page.locator('a.cardlink').filter({hasText:'改动版 · 第 2 步'}).click()
   await page.waitForSelector('#game h3')
   assert.equal(await page.inputValue('#version'),'v')
   assert.equal(await page.inputValue('#seek'),'1')
   await page.evaluate(()=>answerQuiz(roundTask.correct))
   assert(await page.evaluate(()=>!study[19].mistakes.includes('step:v:1')))
   const inspected=await page.evaluate(()=>{
    const failures=[]
    function check(where){
     const body=$('paper').textContent
     if(/undefined|\[object Object\]|NaN/.test(body))failures.push([where,body.match(/.{0,18}(?:undefined|\[object Object\]|NaN).{0,20}/)?.[0]])
     if(document.documentElement.scrollWidth>innerWidth+1)failures.push([where,'overflow'])
     if(english&&/[一-龥]/.test(body.replace('<script>no()</script>','')))failures.push([where,body.match(/.{0,24}[一-龥].{0,22}/)[0]])
    }
    let recordings=0,params=0,frames=0
    for(const lang of [false,true]){
     if(english!==lang)switchLanguage()
     for(let k=1;k<=records.length;k++){
      history.replaceState(null,'','#lab'+k);render()
      if(studioState.tab==='model'){
       for(const field of [...$('params').querySelectorAll('[data-field]')]){
        const vs=field.tagName==='SELECT'?[...field.options].map(o=>o.value):[+field.min,+field.max]
        for(const v of vs){
         const run=simulate(records[k-1][4],{[field.dataset.field]:v});params++
         if(!run.steps.length||JSON.stringify(run.steps).includes('undefined'))failures.push([k,v])
        }
       }
       for(let step=0;step<count;step++){move(step);frames++;check([k,step])}
       setTab('record')
      }
      for(const key of ['s','v']){
       load(key);move(count-1);check([k,key]);recordings++
       if($('state').querySelector('pre').textContent!==d[key+'out'])failures.push([k,'output'])
       if([...$('src').children].map(x=>x.querySelector('span').textContent).join('\n')!==d[key])failures.push([k,'source'])
      }
     }
    }
    return {failures:failures.slice(0,10),recordings,params,frames}
   })
   console.log(width,inspected)
   assert.deepEqual(inspected.failures,[])
   assert.deepEqual(await page.evaluate(()=>['alias','copy'].map(kind=>{
    const steps=simulate(kind,{}).steps
    return !!steps.at(-1).out&&steps.at(-1).out===steps.at(-2).out
   })),[true,true])
   assert.deepEqual(await page.evaluate(()=>[2,3,4,5].map(upper=>simulate('patch',{upper,approve:'b'}).steps.at(-1).out)),['FAIL','APPROVED · demo','FAIL','FAIL'])
   // Model behavior, independent of markup and language.
   const results=await page.evaluate(()=>{
    const output=(kind,options={})=>simulate(kind,options).steps.at(-1).out
    const split=Array.from({length:13},(_,j)=>output('stream',{size:j+2}))
    return [output('score'),output('score',{score:'absent'}),output('history'),output('history',{method:'new'}),
      output('recursion'),output('time'),output('time',{par:'b'}),output('race'),output('race',{lock:'b'}),
      output('patch'),output('patch',{upper:3}),output('patch',{upper:3,approve:'b'}),
      output('mcp',{failure:'dup'}),new Set(split).size,split[0],output('stream',{end:'b'}),output('sse'),
      output('agent',{failure:'denied'}).includes('lookup(7)\n'),output('vector',{angle:90}),output('temp',{draw:0}),
      output('rag',{cap:2}),output('tx',{commit:'b'}),output('http',{failure:'json'})]
   })
   assert.deepEqual(results,['TypeError','10','[3]','[]','24','T = 4','T = 12','1','2','FAIL','REVIEW','APPROVED · demo','reject',1,
     '{"n":"π"}\n{"n":2}','{"n":"π"}','{"n":"π"}\n{"n":2}',false,'0','A','∅','∅','json'])
   await page.goto(home+'#review-lab')
   await page.waitForSelector('#fileBody')
   await page.locator('#fileBody a').filter({hasText:'answer'}).first().click()
   assert.match(await page.textContent('#definition'),/def answer/)
   await page.locator('#fileBody a').filter({hasText:'search'}).first().click()
   assert.match(await page.textContent('#definition'),/def search/)
   await go('19')
   await page.selectOption('#version','v')
   await page.click('#next')
   await page.click('#src i >> nth=2')
   await page.click('.toLab')
   await page.waitForSelector('#params')
   await page.click('#go')
   await page.waitForSelector('#practicePanel')
   assert.equal(await page.inputValue('#seek'),'1')
   assert.equal(await page.inputValue('#version'),'v')
   assert.equal(await page.locator('#src .break').count(),1)
   await page.click('#language')
   assert.equal(await page.locator('#src .break').count(),1)
   await go('lab4')
   await page.selectOption('[data-field=method]','deep')
   await page.evaluate(()=>move(2))
   assert.equal(await page.locator('.memory .memnode').count(),6)
   await page.check('#still')
   await page.click('#next')
   assert.equal(await page.evaluate(()=>document.querySelector('#scene').getAnimations({subtree:true}).length),0)
   await page.uncheck('#still')
   await page.click('#wide')
   assert(await page.evaluate(()=>document.body.classList.contains('focus-mode')))
   await page.click('#wide')
   await page.click('#theme')
   assert.equal(await page.locator('html').getAttribute('data-theme'),'dark')
   await page.click('#theme')
   assert.deepEqual(errors,[])
   if(process.env.PREVIEW){
    for(const id of ['lab1','lab4','lab7','lab91','studio','19']){
     await go(id)
     await page.evaluate(async()=>{if(english)switchLanguage();put('speed','1');if($('speed'))$('speed').value='1';scrollTo(0,0);if($('seek'))move(2)})
     await page.screenshot({animations:'disabled',path:path.join(process.env.PREVIEW,width+'-'+id+'.png')})
     if(id==='lab4'&&width>1000){
      await page.click('#language')
      await page.screenshot({animations:'disabled',path:path.join(process.env.PREVIEW,width+'-'+id+'-en.png')})
      await page.click('#language')
     }
    }
   }
   await page.close()
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
