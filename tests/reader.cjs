const {chromium}=require('playwright')
const {pathToFileURL}=require('url')
const assert=require('assert/strict')
;(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true})
 try{
 const url=pathToFileURL(require('path').resolve(__dirname,'../index.html')).href
 for(const width of [1366,375]){
 const page=await browser.newPage({viewport:{width,height:810},offline:true})
 const errors=[]
 page.on('pageerror',e=>{errors.push(e.message);console.log(e.message)})
 page.setDefaultTimeout(5000)
 await page.goto(url+'#19')
 await page.waitForSelector('#version')
 assert.equal(await page.locator('html').getAttribute('lang'),'zh-CN')
 assert.equal(await page.locator('#repo').getAttribute('href'),'https://github.com/hanhandan1/read-python-in-agent-era')
 await page.selectOption('#version','v')
 await page.locator('#next').click()
 await page.locator('#check').click()
 await page.click('#guess summary')
 await page.click('#guess [data-mode="s"]')
 await page.click('#guess [data-mode="v"]')
 await page.locator('#paper h2').nth(2).evaluate(e=>e.scrollIntoView({block:'center'}))
 await page.click('#language')
 assert.match(await page.textContent('#feedback'),/^Correct/)
 assert.equal(await page.locator('#version').inputValue(),'v')
 assert.equal(await page.locator('#seek').inputValue(),'1')
 assert.equal(await page.locator('#check').textContent(),'✓ Read')
 assert.equal(await page.locator('#paper h1').textContent(),'Missing fields in dictionaries')
 assert.equal(await page.evaluate(()=>document.querySelector('#paper h2:nth-of-type(3)').getBoundingClientRect().top<810),true)
 if(width<600)await page.click('#menu')
 await page.fill('#query','闭包')
 assert(await page.locator('#toc a[href="#132"]').count())
 await page.fill('#query','')
 await page.locator('#library summary').click()
 await page.locator('#library a[href="#read-projects-assistant"]').click()
 await page.waitForSelector('.guide h1')
 await page.click('#language')
 assert.match(await page.textContent('.guide h1'),/编程助手/)
 await page.click('#language')
 await page.click('#theme')
 assert.equal(await page.locator('html').getAttribute('data-theme'),'dark')
 await page.click('#theme')
 await page.click('#resume')
 await page.reload()
 await page.waitForSelector('#version')
 assert.equal(await page.locator('html').getAttribute('lang'),'en')
 await page.evaluate(()=>window.scrollTo(0,0))
 if(width<600){
 await page.click('#menu')
 await page.click('#menu')
 }
 const results=await page.evaluate(()=>{
 let bad=[]
 function check(id){
   if(english && /[一-龥]/.test($('paper').textContent))bad.push([id,'Chinese text',$('paper').textContent.match(/.{0,20}[一-龥].{0,20}/)?.[0]])
   if(document.documentElement.scrollWidth>innerWidth+1)bad.push([id,'overflow',document.documentElement.scrollWidth])
   for(const el of $('paper').querySelectorAll('a[href]')){
     let ref=el.getAttribute('href')
     if(ref==='#0'&&!el.classList.contains('away'))bad.push([id,ref])
     if(!ref.startsWith('https:')&&!Object.hasOwn(pages,ref.slice(1))&&!/^#(?:lab)?\d+$/.test(ref))bad.push([id,ref])
   }
 }
 for(const lang of [true,false]){
  if(english!==lang)switchLanguage()
  for(const id of [...book.map(x=>x.n),...labs.map((_,j)=>'lab'+(j+1)),...Object.keys(pages)]){
    history.replaceState(null,'','#'+id)
    render()
    if(!pages[id]){
     move(count-1)
     if(!lab){
      load('v');move(count-1)
      if(!$('paper').querySelector('h1').textContent.includes(d.title))bad.push([id,'heading'])
     }
    }
    check(id)
  }
 }
 return [bad.length,bad.slice(0,8),book.length,labs.length,Object.keys(pages).length]
 })
 console.log(width,results)
 await page.goto(url+'?lang=en#lab1')
 await page.waitForSelector('#scene')
 await page.click('#next')
 await page.click('#language')
 assert.equal(await page.locator('#seek').inputValue(),'1')
 await page.goto(url+'?lang=zh-CN#158')
 await page.waitForSelector('#version')
 assert.equal(await page.locator('html').getAttribute('lang'),'zh-CN')
 assert.equal(await page.locator('footer a').last().getAttribute('href'),'#1')
 assert.deepEqual(errors,[])
 if(results[0])process.exitCode=1
 await page.close()
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
