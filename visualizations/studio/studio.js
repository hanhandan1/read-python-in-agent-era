// Reader integration. Original chapter numbers, lab URLs and storage keys stay stable.
const {groups,records}=curriculum
const returnPoints=new Map()
document.addEventListener('click',event=>{
 const a=event.target.closest('a[href^="#"]')
 if(!a||!$('version')||lab)return
 returnPoints.set(n,{mode,index,y:window.scrollY,points:[...studioState.points],graph:$('graphPane')?.open||false})
})
const chapterLab=j=>records.findIndex(r=>r[1]===j)+1
const promptAt=j=>records[j-1][english?3:2]
const safe=s=>esc(s).replaceAll('"','&quot;').replaceAll("'",'&#39;')
const ids=rows=>rows.map(k=>`<a href="#${k}">${fmt(k)} · ${esc(book[k-1].title)}</a>`).join(' ')
const studioState={id:null,tab:'',values:{},points:new Set(),sim:null,lens:null,cat:-1,q:'',prev:null,track:0}
for(const row of records.slice(16)){
 labs.push([zh.book[row[1]-1].title,row[1]])
 labEN.push([en.book[row[1]-1].title])
}
const storeKey='studio11'
let study=get(storeKey,{})
const isChapter=k=>Number.isInteger(k)&&k>=1&&k<=zh.book.length
function persist(){
 try{localStorage.setItem('pyread_'+storeKey,JSON.stringify(study))}
 catch(e){if($('savewarn'))$('savewarn').textContent=t('本机存储不可用，请导出学习记录。','Storage unavailable. Export your progress.')}
}
function logStudy(k,val){
 study[n]??={}
 study[n][k]=val
 persist()
}
function level(j){
 const s=study[j]||{}
 return s.master?3:s.practiced?2:done.has(j)?1:0
}
const labels=()=>t(['未学习','已读','已练习','已掌握'],['New','Read','Practiced','Mastered'])
function mark(){markRead();if($('localLevel'))$('localLevel').textContent=labels()[level(n)]}
// Old backups identify only the activity. New entries also identify the question.
function validMistake(key,j){
 if(typeof key!=='string')return false
 if(Object.hasOwn(challengeNames,key)||/^sort:[sv]$/.test(key))return true
 if(/^fault:[1-9]\d*$/.test(key))return +key.slice(6)<=faultBank.length
 const step=/^step:([sv]):(0|[1-9]\d*)$/.exec(key)
 return !!step&&+step[2]<book[j-1][step[1]+'tr'].length-1
}
function mistakeLabel(key){
 const [task,part,frame]=key.split(':')
 const label=mix(challengeNames[task])
 if(!part)return label
 if(task==='fault')return label+' · '+part
 const version=part==='s'?t('原例','Original'):t('改动版','Variant')
 return label+' · '+version+(frame===undefined?'':' · '+t('第 '+(+frame+1)+' 步','Step '+(+frame+1)))
}
function trackAnswer(ok,question){
 logStudy('practiced',true)
 const errors=study[n].mistakes||[]
 logStudy('mistakes',ok?errors.filter(k=>k!==question&&k!==question.split(':')[0]):[...new Set([...errors,question])])
 if($('localLevel'))$('localLevel').textContent=labels()[level(n)]
}
function predict(choice){
 checkGuess(choice)
 trackAnswer(choice==='v','predict')
}
function nav(){
 bookNav()
 $('studio-links').innerHTML=`<a href="#studio">${t('实验室','Studio')} · 115</a><a href="#paths">${t('路线','Paths')}</a><a href="#study">${t('我的学习','My study')}</a>`
}
$('studio-links').onclick=()=>document.body.classList.remove('show')
function switchLanguage(){
 const breaks=[...studioState.points],temp=$('editSource')?.value,keepEdit=temp!==undefined&&temp!==d.s
 const pair=$('parallel')&&!$('parallel').hidden,task=$('game')?.dataset.key,open=$('practicePanel')?.open
 switchBookLanguage()
 if(keepEdit&&$('editSource'))$('editSource').value=temp
 if(pair&&$('parallel'))togglePair()
 if($('src'))for(const row of breaks)if(!studioState.points.has(row)&&$('src').children[row-1])toggleBreak(row)
 if(open&&$('game')&&task)challenge(task)
}
function controls(){
 return baseControls().replace('</small></div>',`</small><select id="speed" aria-label="${t('播放速度','Playback speed')}" onchange="put('speed',this.value);if(timer){stop();play()}">${[0.25,0.5,1,1.5,2].map(s=>`<option value="${s}" ${s==get('speed',1)?'selected':''}>${s}×</option>`).join('')}</select><label><input type="checkbox" id="still" ${get('still',false)?'checked':''} onchange="put('still',this.checked);document.body.classList.toggle('still',this.checked)">${t('减少动态','Reduce motion')}</label></div>`)
}
function play(){
 if(timer){stop();return}
 if(index===count-1)move(0)
 if(count<=1)return
 $('play').textContent=t('暂停','Pause')
 timer=setInterval(()=>move(index+1,true),1500/(Number($('speed').value)||1))
}
function focusMode(){
 const on=document.body.classList.toggle('focus-mode')
 $('wide').textContent=on?t('退出全屏','Exit full screen'):t('全屏','Full screen')
 if(on){document.documentElement.requestFullscreen?.().catch(()=>{});scrollTo(0,0)}
 else if(document.fullscreenElement)document.exitFullscreen()
}
document.addEventListener('fullscreenchange',()=>{
 if(!document.fullscreenElement){document.body.classList.remove('focus-mode');if($('wide'))$('wide').textContent=t('全屏','Full screen')}
})
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&document.body.classList.contains('focus-mode')&&$('wide'))focusMode()
 if(!$('next')||e.target.closest('input,textarea,select,button,[role=button],a')||e.altKey||e.ctrlKey||e.metaKey)return
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();move(index+(e.key==='ArrowRight'?1:-1))}
})
function headerTools(){
 return `<div class="tools"><a href="#studio">${t('全部实验','All labs')}</a><a href="#paths">${t('学习路线','Paths')}</a><a href="#assistant">${t('编程助手 · 18 站','Assistant · 18')}</a><a href="#library-guide">${t('库精读','Libraries')}</a></div>`
}
function studioHome(){
 const state=studioState
 $('paper').innerHTML=`<div class="ey">PY.READ　/　STUDIO　1.2</div><h1>${t('代码实验室','Code studio')}</h1>
 <p>${t('115 个实验，12 个主题。先选一个问题，再观察代码、变量和输出。带「可调」标记的实验还可以改变条件。','115 labs in 12 topics. Choose a question and follow the code, state and output. Adjustable labs include an interactive model.')}</p>
 ${headerTools()}<div class="wrap"><input id="labQuery" type="search" value="${safe(state.q)}" placeholder="${t('查实验、章号或代码','Search labs, chapters or code')}" oninput="studioState.q=this.value;listLabs()"><small id="found"></small></div><div class="tabs" id="filters"></div><div class="catalogue" id="lablist"></div>`
 listLabs()
}
function listLabs(){
 const {cat,q}=studioState
 $('filters').innerHTML=[[t('全部','All'),-1],[t('可调模拟','Adjustable'),-2],...groups.map((g,i)=>[mix(g),i])].map(([label,i])=>`<button class="${cat===i?'on':''}" onclick="studioState.cat=${i};listLabs()">${label}</button>`).join('')
 let found=0
 $('lablist').innerHTML=records.map(([group,k,z,e,kind],i)=>{
  const entry=book[k-1]
  if((cat===-2&&!kind)||(cat>=0&&cat!==group)||![fmt(k),fmt(i+1),z,e,entry.s,entry.title,...groups[group]].join(' ').toLowerCase().includes(q.trim().toLowerCase()))return ''
  found++
  return `<a class="cardlink" href="#lab${i+1}"><i>${fmt(i+1)}</i><div><strong>${esc(promptAt(i+1))}</strong><small>${fmt(k)} · ${mix(groups[group])}${kind?t('　可调',' · Adjustable'):''}${study[k]?.master?'　✓':''}</small></div></a>`
 }).join('')||t('没有匹配结果，换个关键词试试。','No matches. Try another query.')
 $('found').textContent=found+' / '+records.length
}
function studyPanel(){
 const s=study[n]||{}
 return `<details class="sidebox" id="journal"><summary>${t('收藏、笔记和掌握度','Bookmarks, notes and mastery')} · <span id="localLevel">${labels()[level(n)]}</span></summary>
 <div class="wrap"><label><input type="checkbox" ${s.star?'checked':''} onchange="logStudy('star',this.checked)">${t('收藏本章','Bookmark')}</label>
 <label><input type="checkbox" ${s.master?'checked':''} onchange="logStudy('master',this.checked);$('localLevel').textContent=labels()[level(n)]">${t('我能独立解释','I can explain this')}</label>
 <a href="#study">${t('管理学习记录','Manage progress')}</a></div>
 <textarea rows="3" maxlength="8000" oninput="logStudy('note',this.value)" placeholder="${t('笔记保存在当前浏览器，请定期导出。','Saved in this browser. Export regularly.')}">${esc(s.note||'')}</textarea><small id="savewarn" role="status"></small></details>`
}
function downloadText(name,body,type='text/plain'){
 const href=URL.createObjectURL(new Blob([body],{type}))
 const a=document.createElement('a');a.href=href;a.download=name;a.click()
 setTimeout(()=>URL.revokeObjectURL(href),1500)
}
function exportStudy(){
 downloadText('pyread-1.2.json',JSON.stringify({format:'pyread-1.2',study,done:[...done],last},null,2),'application/json')
}
async function importStudy(file){
 if(!file)return
 const status=$('savewarn')
 try{
  if(file.size>8e6)throw Error()
  const data=JSON.parse(await file.text())
  if(!['pyread-1.1','pyread-1.2'].includes(data?.format)||!Array.isArray(data.done)||!data.done.every(isChapter)||!isChapter(data.last)||!data.study||Array.isArray(data.study)||typeof data.study!=='object')throw Error()
  const merged=structuredClone(study)
  for(const [k,v] of Object.entries(data.study)){
   if(!isChapter(+k)||String(+k)!==k||typeof v!=='object'||!v||Array.isArray(v))throw Error()
   const old=merged[k]||{}
   const row={...old}
   for(const prop of ['master','star','practiced'])if(v[prop]===true)row[prop]=true
   if(v.note!==undefined){
    if(typeof v.note!=='string')throw Error()
    const previous=old.note||''
    const duplicate=('\n\n'+previous+'\n\n').includes('\n\n'+v.note+'\n\n')
    if(v.note&&!duplicate)row.note=[previous,v.note].filter(Boolean).join('\n\n')
    if(row.note?.length>8000){
     status.textContent=t('第 '+k+' 章合并后超过 8000 字符。请先缩短笔记，本次未导入任何记录。','Chapter '+k+' would exceed 8,000 characters. Shorten the notes first. No records imported.')
     return
    }
   }
   if(v.mistakes!==undefined){
    if(!Array.isArray(v.mistakes)||!v.mistakes.every(x=>validMistake(x,+k)))throw Error()
    row.mistakes=[...new Set([...(old.mistakes||[]),...v.mistakes])]
   }
   merged[k]=row
  }
  const combined=new Set([...done,...data.done])
  const updates=[['last',data.last],['done',[...combined]],[storeKey,merged]]
  const written=[]
  try{
   for(const [key,value] of updates){
    const name='pyread_'+key,prior=localStorage.getItem(name)
    localStorage.setItem(name,JSON.stringify(value))
    written.push([name,prior])
   }
  }catch(error){
   for(const [name,prior] of written.reverse()){
    if(prior===null)localStorage.removeItem(name)
    else localStorage.setItem(name,prior)
   }
   throw error
  }
  study=merged;done=combined;last=data.last
  nav();myStudy()
  $('savewarn').textContent=t('已合并，保留原笔记。','Merged. Original notes preserved.')
 }catch(e){status.textContent=t('无法导入。请检查文件格式、大小或浏览器存储空间。','Import failed. Check the file format, size and storage quota.')}
}
function myStudy(){
 const rows=book.filter(x=>level(x.n)||study[x.n]?.note||study[x.n]?.star||study[x.n]?.mistakes?.length)
 $('paper').innerHTML=`<div class="ey">PY.READ　/　1.2</div><h1>${t('我的学习','My study')}</h1>${headerTools()}
 <div class="wrap">${labels().map((l,i)=>`<span>${l} <strong>${book.filter(x=>level(x.n)===i).length}</strong>　</span>`).join('')}</div>
 <p>${t('标记读完与掌握度分开保存。做错的题进入错题本，答对原题后移出。导入会合并记录并切换续读章节。','Reading and mastery are separate. Retry a missed task to clear it. Import merges progress and restores the resume chapter.')}</p>
 <div class="tools"><button onclick="exportStudy()">${t('导出记录','Export')}</button><button onclick="$('importfile').click()">${t('合并导入','Import & merge')}</button><input type="file" hidden id="importfile" accept=".json" onchange="importStudy(this.files[0]);this.value=''"><small id="savewarn" role="status"></small></div>
 <h2>${t('错题本','Retry queue')}</h2>${rows.flatMap(x=>(study[x.n]?.mistakes||[]).filter(key=>validMistake(key,x.n)).map(key=>`<a class="cardlink" href="#${x.n}" onclick="queueRetry(${x.n},'${key}')">${fmt(x.n)}　${esc(x.title)} · ${esc(mistakeLabel(key))}</a>`)).join('')||'—'}
 <h2>${t('收藏与学习记录','Bookmarks and history')}</h2>${rows.sort((a,b)=>(+!!study[b.n]?.star)-(+!!study[a.n]?.star)).map(x=>`<div class="mini"><a href="#${x.n}">${study[x.n]?.star?'★ ':''}${fmt(x.n)}　${esc(x.title)}</a> · ${labels()[level(x.n)]}${study[x.n]?.note?'<pre>'+esc(study[x.n].note)+'</pre>':''}</div>`).join('')||'—'}`
}
function queueRetry(j,key){studioState.retry={j,key}}
function togglePair(){
 const pane=$('parallel');pane.hidden=!pane.hidden
 if(pane.hidden)return
 const a=zh.book[n-1],b=en.book[n-1]
 const pair=(x,y)=>`<div class="pair"><div lang="zh-CN">${x}</div><div lang="en">${y}</div></div>`
 pane.innerHTML=pair('<b>'+esc(a.title)+'</b>','<b>'+esc(b.title)+'</b>')+pair(txt(a.intro),txt(b.intro))+a.notes.map((_,i)=>pair(...[a,b].map(x=>'<code>'+esc(x.s.split('\n')[i])+'</code>'+txt(x.notes[i])))).join('')+
 pair(txt(a.why),txt(b.why))+pair(txt(a.q),txt(b.q))+pair(txt(a.a),txt(b.a))
}
function splitCode(line){
 return line.match(/#[^\n]*|[rfbuRFBU]{0,2}(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|[\p{L}_][\p{L}\p{N}_]*|\d+(?:\.\d+)?|(?:\*\*|\/\/|[!<>=:+*/|-]=|->|\.\.\.)|\s+|./gu)||[]
}
function lexKey(tok,line){
 const keys=d[mode+'k']
 const direct={'(':'()',')':'()','[':'[]',']':'[]','{':'{}','}':'{}'}
 if(direct[tok])return direct[tok]
 if(/^\d/.test(tok))return t('数字','numbers')
 if(tok.match(/^[rfbu]*['"]/i))return /^f/i.test(tok)?t('f串','f-string'):t('引号','quotes')
 if(tok==='join'&&line.includes('posixpath'))return 'posixpath.join'
 const named=keys.find(k=>k.split('.').at(-1)===tok&&k!==tok)
 if(named)return named
 return keys.includes(tok)||(!Object.hasOwn(d[mode+'tr'][index]?.[2]||{},tok)&&Object.hasOwn(lex,tok))?tok:null
}
function actualType(name,at=index){
 return esc(d[mode+'tr'][at][5][name])
}
function explainLine(row,pick=-1){
 const line=d[mode].split('\n')[row-1]
 if(line===undefined)return
 studioState.lens={row,pick}
 const words=splitCode(line),current=words[pick],vars=d[mode+'tr'][index][2]
 const tokens=words.map((v,i)=>[v,i]).filter(([v])=>v.trim())
 const selected=current?[[current,pick]]:tokens
 const defs=[...new Set(selected.map(([w])=>lexKey(w,line)).filter(k=>k&&Object.hasOwn(lex,k)))]
 const names=[...new Set(selected.map(([w])=>w).filter(w=>Object.hasOwn(vars,w)))]
 const first=current?d[mode].split('\n').findIndex(x=>splitCode(x).includes(current)):-1
 const lens=$('lens')
 if(!lens)return
 lens.innerHTML=`<div class="bar"><strong>${t('第 '+row+' 行','Line '+row)} · ${esc(current||t('整行','All symbols'))}</strong><button onclick="studioState.lens=null;$('lens').replaceChildren()">${t('收起','Close')}</button></div>
 <p>${txt((mode==='s'?d.notes:d.vn)[row-1])}</p>
 <div class="wrap">${tokens.map(([w,i])=>`<button class="${i===pick?'on':''}" onclick="explainLine(${row},${i})">${esc(w)}</button>`).join('')}<button onclick="explainLine(${row})">${t('整行','Whole line')}</button></div>
 ${names.map(w=>`<pre>${esc(w)} · ${actualType(w)} → ${esc(vars[w])}</pre>`).join('')}
 ${current&&!defs.length&&!names.length?`<p>${t('当前帧没有记录这个符号的独立值。先看它在源码中首次出现的位置。','No standalone value for this token in this frame. Check its first occurrence.')} <button onclick="jumpLine(${first+1})">L${first+1}</button></p>`:''}
 ${glossary(defs)}`
}
function jumpLine(row){
 const at=d[mode+'tr'].findIndex(f=>f[0]===row)
 if(at>=0)move(at)
 explainLine(row)
}
function toggleBreak(row){
 const set=studioState.points
 if(set.has(row))set.delete(row);else set.add(row)
 const elem=$('src').children[row-1]
 elem.classList.toggle('break',set.has(row))
 elem.querySelector('i').setAttribute('aria-pressed',String(set.has(row)))
}
function wireCode(){
 const src=$('src')
 for(const [j,node] of [...src.children].entries()){
  const line=d[mode].split('\n')[j]
  const span=node.querySelector('span'),num=node.querySelector('i')
  num.title=t('切换断点','Toggle breakpoint');num.role='button';num.tabIndex=0
  num.setAttribute('aria-label',num.title+' '+(j+1));num.setAttribute('aria-pressed',String(studioState.points.has(j+1)))
  node.classList.toggle('break',studioState.points.has(j+1))
  span.innerHTML=splitCode(line).map((w,i)=>{
   if(!w.trim())return w
   const cls=/^[rfbu]*['"]/i.test(w)?'str':/^\d/.test(w)?'num':/^(if|else|def|for|while|and|or|in|return|class|from|import|as|not|is|with|async|await|yield|try|except|None|True|False)$/.test(w)?'kw':Object.hasOwn(lex,w)?'fn':''
   return `<span class="tok ${cls}" data-index="${i}" role="button" tabindex="0">${esc(w)}</span>`
  }).join('')
  node.onclick=e=>{if(e.target===num)toggleBreak(j+1);else explainLine(j+1,+(e.target.dataset.index??-1))}
 }
 src.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.target.click()}}
}
function load(m){
 studioState.lens=null;studioState.points.clear()
 if($('lens'))$('lens').replaceChildren()
 if($('version'))$('version').value=m
 loadBook(m)
 wireCode()
 updateTips()
 if($('game'))challenge('step')
}
function updateTips(){
 const vars=d[mode+'tr'][index][2]
 for(const token of $('src').querySelectorAll('.tok')){
  const w=token.textContent,v=vars[w]
  token.title=Object.hasOwn(vars,w)?w+' · '+actualType(w)+' → '+v:t('点击查看解释','Inspect token')
 }
}
function syncRange(i,auto){
 if(!auto)stop()
 index=Math.max(0,Math.min(count-1,i))
 if(index===count-1)stop()
 $('seek').max=count-1;$('seek').value=index
 $('pos').textContent=(index+1)+' / '+count
 $('prev').disabled=!index;$('next').disabled=index===count-1
}
function traceBoard(){
 const frames=d[mode+'tr'],[row,stack,vars,out,aliases]=frames[index],before=frames[index-1]
 const scene=$('scene')
 const previous=before&&before[1].join('/')===stack.join('/')?before[2]:{}
 const keyList=Object.keys(vars)
 const changed=keyList.filter(k=>previous[k]!==vars[k]||before?.[5][k]!==frames[index][5][k])
 const labels=keyList.map((k,i)=>`<div class="mem"><button class="chip" onclick="inspectValue(${i})">${esc(k)} · ${actualType(k)}</button><span class="beam"></span><button class="obj ${changed.includes(k)?'new':''}" onclick="inspectValue(${i})">${esc(vars[k])}</button></div>`).join('')
 const route=frames.slice(Math.max(0,index-4),index+4).map(x=>x[0]?'L'+x[0]:'✓')
 const visible=stack.map(x=>'<span>'+esc(scopeName(x))+'</span>').join('')
 scene.innerHTML=`<div class="kicker">${t('主线程 · 行事件','MAIN THREAD · LINE EVENTS')}</div>${tape(route,Math.min(index,4))}
 <div class="stack">${visible}</div>${labels||`<p>${t('尚无记录值，下一步观察作用域。','No recorded values. Step forward to inspect the scope.')}</p>`}
 ${aliases.map(g=>output(t('共用','Shared'),g.join(' ↔ '))).join('')}
 <div id="watch" role="status"></div><div class="walk"><small>${t('蓝线连接名字和值，浅绿色标出本帧变化。点击变量查看历史。','Lines connect names to values. Pale green marks a change. Select a name for history.')}</small></div>`
}
function inspectValue(j){
 const frames=d[mode+'tr'],here=frames[index],name=Object.keys(here[2])[j]
 const snapshots=frames.slice(0,index+1).flatMap(([row,stack,vars],k)=>{
  if(stack.join('/')!==here[1].join('/')||!Object.hasOwn(vars,name))return []
  const v=vars[name]
  return [`<button class="chip" onclick="move(${k})">#${k+1} · ${actualType(name,k)} ${esc(v)}</button>`]
 })
 $('watch').innerHTML=`<div class="walk"><strong>${esc(name)}</strong> · ${t('相同调用路径的记录','History for this call path')}</div><div class="tape">${snapshots.join(arrow)}</div>`
}
function move(i,auto=false){
 const s=studioState
 if(lab&&s.tab==='model'){
  syncRange(i,auto)
  const step=s.sim.steps[index]
  $('scene').innerHTML=`<div class="kicker">${t('本地原理模拟','LOCAL MODEL')}　·　${fmt(index+1)}</div><h3>${esc(step.label)}</h3>${step.scene}<p>${esc(step.why)}</p>`
  $('state').innerHTML=step.out?`<strong>${t('本步结果','Observation')}</strong><pre>${esc(step.out)}</pre>`:`<div class="bar"><strong>${esc(step.label)}</strong><code>${esc(step.line)}</code></div>`
  for(const [k,el] of [...$('src').children].entries())el.classList.toggle('lit',k===index)
 }else{
  const original=lab
  try{lab=null;moveBook(i,auto)}finally{lab=original}
  if($('scene'))traceBoard()
  if($('src').querySelector('.tok'))updateTips()
  if(s.lens)explainLine(s.lens.row,s.lens.pick)
 }
 const active=$('src')?.querySelector('.lit')
 if(active){
  const el=$('src'),diff=active.getBoundingClientRect().top-el.getBoundingClientRect().top
  if(diff<0||diff+active.offsetHeight>el.clientHeight)el.scrollTop+=diff-el.clientHeight/2
  if(auto&&active.classList.contains('break'))stop()
 }
 if($('trail')){
  const frames=s.tab==='model'?s.sim.steps:d[mode+'tr']
  const l=Math.max(0,index-5)
  $('trail').innerHTML=frames.slice(l,index+9).map((f,j)=>`<button class="${j+l===index?'at':''}" onclick="move(${j+l})">${j+l+1} · ${esc(f.label??(f[0]?'L'+f[0]:'✓'))}</button>`).join('')
  const cur=$('trail').querySelector('.at')
  if(cur)$('trail').scrollLeft=cur.offsetLeft-$('trail').offsetLeft-$('trail').clientWidth/2+30
 }
 if($('game')?.dataset.key==='step')challenge('step')
}
function setTab(tab){
 studioState.tab=tab;studioState.points.clear()
 renderLab({mode,index:0})
}
function rebuildSim(reset=false){
 stop()
 const s=studioState
 if(reset)s.values={}
 s.sim=simulate(records[s.id-1][4],s.values)
 $('params').innerHTML=s.sim.fields+`<button onclick="rebuildSim(true)">${t('恢复参数','Defaults')}</button>`
 $('params').oninput=e=>{if(e.target.type==='range')e.target.nextElementSibling.value=e.target.value}
 $('params').onchange=e=>{
  const el=e.target
  if(!el.dataset.field)return
  s.values[el.dataset.field]=el.type==='range'?Number(el.value):el.value
  rebuildSim()
  $('params').querySelector('[data-field="'+el.dataset.field+'"]')?.focus({preventScroll:true})
 }
 count=s.sim.steps.length
 $('src').innerHTML=s.sim.steps.map((f,i)=>`<div class="${s.points.has(i+1)?'break':''}"><i role="button" tabindex="0" title="${t('切换断点','Breakpoint')}" onclick="toggleBreak(${i+1})">${i+1}</i><span class="tok" role="button" tabindex="0" onclick="move(${i})">${esc(f.line)}</span></div>`).join('')
 $('src').onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.target.click()}}
 move(0)
}
function renderLab(saved){
 stop()
 const s=studioState,j=s.id,row=records[j-1]
 const [group,k,z,e,kind]=row
 s.tab||=kind?'model':'record'
 const model=s.tab==='model',at=saved?.index??0
 const brief=j<=16?(english?labEN[j-1].slice(1):labs[j-1].slice(2)):[]
 $('paper').classList.add('lab-live')
 $('paper').innerHTML=`<div class="ey"><a href="#studio">${t('实验室','Studio')} 1.2</a> / ${mix(groups[group])} / ${fmt(j)} · 115</div>
 <div class="studio-title"><h1>${esc(promptAt(j))}</h1><button id="wide" onclick="focusMode()">${document.body.classList.contains('focus-mode')?t('退出全屏','Exit full screen'):t('全屏','Full screen')}</button></div>
 <div class="tools"><a href="#${n}">${fmt(n)} · ${esc(d.title)}</a>
 ${kind?`<button class="${model?'on':''}" onclick="setTab('model')">${t('可调模拟','Interactive model')}</button>`:''}
 <button class="${model?'':'on'}" onclick="setTab('record')">${t('Python 实录','Python trace')}</button>
 ${model?'':versionPicker()}<a href="#study">${t('我的学习','My study')}</a></div>
 <small>${model?t('本地原理模拟 · 代码区为步骤摘要，调整参数后从头播放。','Local model · The steps are illustrative. Adjust a setting to restart.'):t('Python 3.13 实录 · 高亮行即将执行，只展示记录的主线程状态。','Recorded Python 3.13 run · The highlighted line runs next. Only recorded main-thread state is shown.')} ${t('点行号设断点，方向键单步。','Toggle breakpoints on numbers. Use arrow keys to step.')}</small>
 ${model?'<div class="optionbar" id="params"></div>':''}
 <div class="room"><section><div class="code" id="src"></div><div class="mini" id="lens"></div></section>
 <section><div class="board" id="scene" aria-live="polite"></div></section></div>
 ${controls()}<div class="trail" id="trail"></div><div class="trace" id="state" aria-live="polite"></div>
 ${brief.length?`<details class="mini"><summary>${t('复习图解','Review walkthrough')} · ${esc(labName(j-1))}</summary>${brief.map(x=>{const [a,b,c,msg]=x.split('|');return '<p><strong>'+esc(a)+'</strong>　'+esc(b)+' → '+esc(c)+'<br>'+esc(msg)+'</p>'}).join('')}</details>`:''}
 <details class="mini"><summary>${t('对照挑战','Variant challenge')}</summary><p>${txt(d.q)}</p><a href="#${n}">${t('回原章预测结果','Predict the output in the lesson')} →</a></details>
 ${model?'':games()}${studyPanel()}
 <footer><a href="#lab${j===1?115:j-1}">← ${t('上一实验','Previous')}</a><a href="#studio">${t('实验目录','All labs')}</a><a href="#lab${j===115?1:j+1}">${t('下一实验','Next')} →</a></footer>`
 if(model)rebuildSim()
 else{load(saved?.mode??'s');challenge('step')}
 move(at)
}
function versionPicker(){
 return `<select id="version" aria-label="${t('代码版本','Version')}" onchange="load(this.value)"><option value="s">${t('原例','Original')}</option><option value="v">${t('改动版','Variant')}</option></select>`
}
function chapterExtras(){
 const j=chapterLab(n),num=j||records.findIndex(r=>partOf(r[1])===partOf(n))+1
 const ref=num||1
 const link=`<a class="toLab" href="#lab${ref}">▷ ${j?t('本章实验','Lab'):t('相关实验','Related lab')} · ${fmt(ref)}</a>`
 $('paper').querySelector('h1').insertAdjacentHTML('afterend',`<div class="tools">${link}<button id="pairToggle" onclick="togglePair()">中 / EN · ${t('对照','Compare')}</button><button onclick="$('journal').open=true;$('journal').scrollIntoView({block:'center'})">${t('笔记','Notes')}</button><a href="#map">${t('前后知识','Connections')}</a><a href="#paths">${t('学习路线','Paths')}</a></div><div class="sidebox" id="parallel" hidden></div>`.replace('中 / EN',t('中 / EN','ZH / EN')))
 $('src').insertAdjacentHTML('beforebegin',`<small>${t('点击代码查符号与变量，点击行号设置断点。','Inspect tokens or values. Select a line number to toggle a breakpoint.')}</small>`)
 $('src').insertAdjacentHTML('afterend','<div id="lens" class="mini"></div>')
 $('state').insertAdjacentHTML('afterend',`<details id="graphPane" class="mini"><summary>${t('调用栈与变量动画','Stack and variable animation')}</summary><div class="board" id="scene"></div><div id="trail" class="trail"></div></details>`)
 $('guess').insertAdjacentHTML('beforebegin',studyPanel()+games()+editor())
 if(curriculum.course?.reviews)$('guess').insertAdjacentHTML('afterend',reviewLesson())
 traceBoard()
 const r=studioState.retry
 if(r&&r.j===n){
  studioState.retry=null
  const [task,part,frame]=r.key.split(':')
  if(task==='fault')studioState.fault=part?+part-1:0
  if(task==='step'||task==='sort'){
   load(part||'s')
   if(task==='step')move(Number(frame||0))
  }
  const target=task==='predict'?$('guess'):$('practicePanel')
  target.open=true
  if(task!=='predict')challenge(task)
  requestAnimationFrame(()=>target.scrollIntoView({block:'center'}))
 }
}
const customPages=['study','paths','map','studio','assistant','library-guide','deep-dive','review-lab']
for(const g of guides)for(const key of customPages)g[key]=[key,'',false]
function render(saved){
 stop()
 const id=location.hash.slice(1),s=studioState
 if(!saved){
  if(document.body.classList.contains('focus-mode')&&$('wide'))focusMode()
  document.body.classList.remove('show')
  s.tab='';s.values={};s.points.clear();s.lens=null
  if(id!=='map')s.map=null
 }
 document.body.classList.toggle('still',get('still',false))
 const j=/^lab\d+$/.test(id)?+id.slice(3):0
 const special=customPages.includes(id)
 $('paper').className=j||special?'studying':''
 if(j&&records[j-1]||special){
  s.id=j;lab=j?labs[j-1]:null;n=j?lab[1]:last;d=book[n-1]
  nav()
  $('go').href='#'+n;$('go').textContent=t('回到书中 ↗','Book ↗')
  if(!saved){
   const aside=document.querySelector('aside')
   const group=document.querySelector('#toc .sel')?.closest('details')
   const item=document.querySelector('#toc .sel')
   aside.scrollTop=group&&j?Math.max(0,group.offsetTop-aside.querySelector('.pin').offsetHeight-4,item.offsetTop+item.offsetHeight-aside.clientHeight+16):0
  }
  if(j)renderLab(saved)
  else if(id==='studio')studioHome()
  else if(id==='study')myStudy()
  else renderCourse(id)
  if(!saved)scrollTo(0,0)
  return
 }
 s.id=0
 const restore=!saved&&!s.retry&&returnPoints.get(+id)
 renderBook(saved||restore)
 $('go').href='#studio';$('go').textContent=t('实验室 ↗','Labs ↗')
 if(!Object.hasOwn(pages,id)){
  chapterExtras()
  if(restore){
   for(const row of restore.points)if($('src').children[row-1])toggleBreak(row)
   $('graphPane').open=restore.graph
   move(restore.index)
   window.scrollTo(0,restore.y)
  }
 }
}
