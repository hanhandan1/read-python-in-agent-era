// Practice is kept separate from playback. No user text is evaluated as JS.
const challengeNames={predict:['预测输出','Predict'],step:['手动执行','Step'],sort:['代码排序','Order code'],wire:['连接引用','References'],debug:['定位错误','Debug'],flow:['工作流','Workflow'],fault:['故障排查','Diagnose']}
function games(){
 return `<details class="challenge" id="practicePanel" ontoggle="if(this.open&&!$('game').dataset.key)challenge('step')"><summary>${t('动手练习 · 7 种方式','Practice · 7 activities')}</summary><div class="tabs" id="gameTabs">${Object.entries(challengeNames).map(([k,name])=>`<button data-task="${k}" onclick="challenge('${k}')">${mix(name)}</button>`).join('')}</div><div id="game"></div><div id="judge" role="status"></div></details>`
}
let roundTask={}
function questionKey(){
 const task=$('game').dataset.key
 if(task==='fault')return 'fault:'+((studioState.fault||0)+1)
 if(task==='step')return 'step:'+mode+':'+index
 if(task==='sort')return 'sort:'+mode
 return task
}
function grade(ok,why,key=questionKey()){
 const view=$('judge')
 view.dataset.key=key;view.className=ok?'ok':'wrong'
 view.textContent=(ok?t('正确。','Correct. '):t('再试一次。','Try again. '))+why
 trackAnswer(ok,key)
}
function quiz(title,answers,correct,reason,src=''){
 roundTask={answers,correct,reason}
 const arr=seq(answers.length)
 if((n+index)%2)arr.reverse()
 $('game').innerHTML=`<h3>${esc(title)}</h3>${src?'<pre>'+esc(src)+'</pre>':''}<div class="wrap">${arr.map(i=>`<button onclick="answerQuiz(${i})">${esc(answers[i])}</button>`).join('')}</div>`
}
function answerQuiz(i){
 const ok=roundTask.correct===i
 if(ok&&$('game').dataset.key==='step'&&index<count-1){
  const msg=roundTask.reason,key=questionKey();move(index+1);grade(true,msg,key)
 }else grade(ok,roundTask.reason)
}
const faultBank=[
 ['GET /rules → timeout','设置超时和有限重试','Set a timeout and bound retries','无限重试','Retry forever','只有幂等操作才适合按本例直接重试。','Only retry an idempotent operation this way.'],
 ['lookup({"id": "x"}) · expected int','在入口校验类型','Validate at the boundary','替换为任意编号','Pick an arbitrary ID','保留原请求以便定位，拒绝不合规参数。','Reject invalid arguments and retain the request context.'],
 ['open("rules.txt") → FileNotFoundError','核对工作目录和路径','Check the working directory and path','直接写入空文件','Write an empty file','先确认应该由谁提供这份输入。','Identify the owner of the missing input first.'],
 ['INSERT → IntegrityError','回滚并核对唯一键','Roll back and check uniqueness','忽略后继续提交','Ignore it and commit','核实本次操作是否应该重复。','Check whether a duplicate is expected.'],
 ['context = 8200 / 8192','保留规则，压缩历史','Keep policy and trim history','去掉必要约束','Remove required constraints','重新计算预算并预留输出空间。','Recompute the budget and reserve output space.'],
 ['tool → invalid JSON','隔离失败结果并记录原因','Isolate the bad response and report it','视作空结果成功','Treat it as an empty success','失败与合法的空集合含义不同。','Failure and an empty result are distinct.'],
 ['lookup(7) → lookup(7) → …','检测重复并限制轮次','Detect repetition and cap turns','增加无限循环','Add an infinite loop','让停止条件同时覆盖重试和正常调用。','Apply the stop rule to retries and regular calls.']
]
function challenge(key){
 const view=$('game')
 if(!view)return
 view.dataset.key=key;$('judge').textContent=''
 for(const el of $('gameTabs').children)el.classList.toggle('on',el.dataset.task===key)
 if(key==='step'){
  if(index===count-1){view.innerHTML=`<button onclick="move(0)">${t('到达末尾，重新开始','Finished. Restart')}</button>`;return}
  const frame=d[mode+'tr'][index+1],row=frame[0]
  const options=[...new Set([row,d[mode+'tr'][index][0],0,1,d[mode].split('\n').length])].slice(0,4).sort((a,b)=>a-b)
  quiz(t('执行高亮行后到哪一行？','Where will control go next?'),options.map(x=>x?'L'+x:t('结束','End')),options.indexOf(row),(mode==='s'?d.notes:d.vn)[d[mode+'tr'][index][0]-1],d[mode].split('\n')[d[mode+'tr'][index][0]-1])
 }else if(key==='predict'){
  quiz(d.q,[d.sout,d.vout],1,d.a,d.v)
 }else if(key==='debug'){
  const i=seq(Math.max(d.s.split('\n').length,d.v.split('\n').length)).find(j=>d.s.split('\n')[j]!==d.v.split('\n')[j])
  const code=d.v.split('\n')
  const rows=seq(Math.max(i+1,code.length))
  quiz(t('要求复现原例输出。对照原例，改动版第一处文本差异在哪一行？','Compare the two listings. Which line first differs in the proposed version?'),rows.map(x=>'L'+(x+1)),i,d.a,rows.map(x=>(x+1)+'  '+(code[x]??'∅')).join('\n'))
 }else if(key==='wire'){
  // Prefer the copy case in lessons about copying. Keep both drills elsewhere.
  const copies=/\.copy\(\)|\b(?:deep)?copy\(|\[:\]/.test(d.s)
  const alias=!copies&&(n%2===1||/\b\w+\s*=\s*\w+\s*$/m.test(d.s))
  view.innerHTML=`<h3>${t('把 b 拖到它引用的对象，或点击对象。','Drag b to its object or tap the target.')}</h3><pre>a = [1]\nb = ${alias?'a':'a.copy()'}\nb.append(2)</pre><div class="wrap"><button id="wireName" draggable="true" ondragstart="event.dataTransfer.setData('text/plain','b')">b</button>→ ${['A · a','B · copy'].map((x,i)=>`<button data-wire="${i}">${x}</button>`).join('')}</div><div id="wireResult"></div>`
  for(const el of view.querySelectorAll('[data-wire]')){
   el.ondragover=e=>e.preventDefault()
   el.onclick=el.ondrop=e=>{e.preventDefault();const ok=+el.dataset.wire===(alias?0:1)
    grade(ok,alias?t('直接绑定后两个名字共享同一个列表。','Both names reach one list.'):t('copy 新建了外层列表。','copy creates a fresh outer list.'))
    $('wireResult').textContent=ok?'a → '+(alias?'[1, 2]':'[1]')+'   b → [1, 2]':''
   }
  }
 }else if(key==='fault'){
  const [code,a,b,c,e,f,g]=faultBank[studioState.fault||0]
  quiz(t('如何处理这次失败？','How should this failure be handled?'),[t(a,b),t(c,e)],0,t(f,g),code)
  view.insertAdjacentHTML('beforeend',`<div class="tabs">${faultBank.map((_,i)=>`<button class="${i===(studioState.fault||0)?'on':''}" onclick="studioState.fault=${i};challenge('fault')">${i+1}</button>`).join('')}</div>`)
 }else{
  const flow=key==='flow'
  const lines=flow?t(['用户输入','检索记忆','模型提议','参数与权限检查','工具调用','回填观察','输出'],['Input','Retrieve memory','Model proposal','Validate & approve','Tool call','Observation','Output']):d[mode].split('\n').filter(x=>x.trim()).slice(0,7)
  roundTask={lines,flow,order:seq(lines.length).reverse()}
  showOrder()
 }
}
function reorder(i,j){
 if(j<0||j>=roundTask.order.length)return
 const list=roundTask.order
 list.splice(j,0,list.splice(i,1)[0])
 $('judge').textContent='';showOrder()
}
function showOrder(){
 const {flow,order,lines}=roundTask
 $('game').innerHTML=`<h3>${flow?t('搭一条先检索、后提议、再审批的工作流','Build a retrieve → propose → approve workflow'):t('按当前源码还原开头几行','Restore the opening lines in source order')}</h3><small>${t('拖动排序，或用上下箭头。','Drag to reorder or use the arrows.')}</small>
 ${order.map((id,i)=>`<div draggable="true" class="sortItem"><span>⋮⋮</span><code>${esc(lines[id])}</code><button onclick="reorder(${i},${i-1})">↑</button><button onclick="reorder(${i},${i+1})">↓</button></div>`).join('')}
 <button class="primary" onclick="checkOrder()">${flow?t('运行模拟','Run model'):t('检查顺序','Check')}</button><div id="orderRun"></div>`
 for(const [i,item] of [...$('game').querySelectorAll('.sortItem')].entries()){
  item.ondragstart=e=>e.dataTransfer.setData('text/plain',String(i))
  item.ondragover=e=>e.preventDefault()
  item.ondrop=e=>{e.preventDefault();const from=+e.dataTransfer.getData('text/plain');if(Number.isInteger(from)&&from>=0&&from<lines.length)reorder(from,i)}
 }
}
function checkOrder(){
 const {flow,order,lines}=roundTask
 const bad=order.findIndex((x,j)=>lines[x]!==lines[j])
 grade(bad<0,bad<0?(flow?t('提议通过检查才进入工具。','The proposal reached the tool only after approval.'):d.why):t('第 '+(bad+1)+' 项应为 ','Expected at position '+(bad+1)+' · ')+lines[bad])
 if(flow){
  const run=$('orderRun')
  run.className='board'
  const events=['Q: weekend?', 'R1: return', 'lookup(1)', 'id=1 ✓', 'lookup → R1','R1: kiosk', 'kiosk [R1]']
  let i=0
  function tick(){
   if(!run.isConnected)return
   run.innerHTML=tape(order.map(x=>lines[x]),i)+output(i===bad?'STOP':'event',i===bad?'?':events[i])
   if(i!==bad&&++i<lines.length)setTimeout(tick,document.body.classList.contains('still')?0:530)
  }
  tick()
 }
}
function editor(){
 return `<details class="mini"><summary>${t('修改代码 · 本地实验','Edit code · Local sandbox')}</summary>
 <p>${t('原例和练习使用已验证的 CPython 实录。自由编辑使用内置的 Python 子集模拟器，支持简单赋值、整数运算、列表、字典、get、append 和 print。完整 Python 请保存后在自己的解释器运行。','Originals and variants use recorded CPython runs. Free edits use a limited Python simulator for simple assignments, integer arithmetic, lists, dictionaries, get, append and print. Save to run full Python locally.')}</p>
 <div class="wrap"><button onclick="fillEditor(d.s)">${t('原例','Original')}</button><button onclick="fillEditor(d.v)">${t('改动版','Variant')}</button><button onclick="fillEditor(book[18].s)">${t('字典练习','Dictionary')}</button><button onclick="fillEditor('a = [1, 2]\\nb = a\\nb.append(3)\\nprint(a)')">${t('引用练习','References')}</button></div>
 <textarea spellcheck="false" rows="7" id="editSource" class="lesson-code" maxlength="16000" oninput="$('editOut').textContent=''">${esc(d.s)}</textarea>
 <div class="wrap"><button class="primary" onclick="runEdit()">${t('运行 / 回放','Run / replay')}</button><button onclick="downloadText(fmt(n)+'.py',$('editSource').value)">${t('保存 .py','Save .py')}</button></div><pre id="editOut" role="status"></pre></details>`
}
function fillEditor(s){$('editSource').value=s;$('editOut').textContent=''}
function runEdit(){
 const s=$('editSource').value.trimEnd(),matches=[d,book[18]].find(x=>x.s===s||x.v===s)
 const result=$('editOut')
 if(matches){result.textContent=t('CPython 实录','CPython recording')+'\n'+(matches.s===s?matches.sout:matches.vout);return}
 try{result.textContent=t('子集模拟','Subset simulation')+'\n'+interpret(s)}
 catch(e){result.textContent=t('停止 · 不支持的语法或错误','Stopped · Unsupported syntax or error')+' · '+e.message}
}
// Deliberately small expression grammar. Reject rather than guessing for unsupported cases.
function interpret(source){
 const env=new Map(),out=[]
 if(source.length>16000)throw Error('size')
 let cost=24000
 function repr(v,path=new Set()){
  if(path.has(v)||--cost<0||path.size>32)throw Error('limit')
  if(v===null)return 'None'
  if(typeof v==='boolean')return v?'True':'False'
  if(typeof v==='string'){cost-=v.length;if(cost<0)throw Error('limit');return "'"+v.replaceAll('\\','\\\\').replaceAll("'","\\'").replaceAll('\n','\\n')+"'"}
  const seen=new Set(path).add(v)
  if(Array.isArray(v))return '['+v.map(x=>repr(x,seen)).join(', ')+']'
  if(v instanceof Map)return '{'+[...v].map(([k,w])=>repr(k,seen)+': '+repr(w,seen)).join(', ')+'}'
  return String(v)
 }
 for(const [j,line] of source.split('\n').entries()){
  if(!line.trim()||line.trim().startsWith('#'))continue
  const tokens=splitCode(line).filter(x=>x.trim()&&!x.startsWith('#'))
  let p=0
  const fail=(msg='SyntaxError')=>{throw Error('L'+(j+1)+' · '+msg+' · '+(tokens[p]||'∎'))}
  const eat=x=>tokens[p]===x?(p++,true):false
  const need=x=>{if(!eat(x))fail()}
  function args(end){
   const xs=[]
   if(!eat(end)){do{xs.push(expr())}while(eat(',')&&tokens[p]!==end);need(end)}
   return xs
  }
  function expr(min=0){
   if(--cost<0)fail('limit')
   const w=tokens[p++];let v
   if(w==='[')v=args(']')
   else if(w==='{'){
    v=new Map()
    if(!eat('}')){
     do{const k=expr();if(typeof k!=='string')fail('str key');need(':');v.set(k,expr())}while(eat(',')&&tokens[p]!=='}')
     need('}')
    }
   }else if(w==='('){v=expr();need(')')}
   else if(w==='None')v=null
   else if(w==='True'||w==='False')v=w==='True'
   else if(w==='-'){v=expr(4);if(typeof v!=='number')fail('TypeError');v=-v}
   else if(/^(0|[1-9]\d*)$/.test(w)&&Number.isSafeInteger(+w))v=+w
   else if(/^(['"]).*\1$/u.test(w)){
    if(/\\(?![ntr\\'"])/.test(w))fail('escape')
    v=w.slice(1,-1).replace(/\\(.)/g,(_,s)=>({n:'\n',t:'\t',r:'\r'})[s]??s)
   }else if(w==='print'&&eat('(')){
    const xs=args(')')
    out.push(xs.map(x=>typeof x==='string'?x:repr(x)).join(' '));v=null
    if(out.join('\n').length>24000)fail('limit')
   }else if(env.has(w))v=env.get(w)
   else fail('NameError '+w)
   while(true){
    if(eat('[')){
     const k=expr();need(']')
     if(v instanceof Map){if(!v.has(k))fail('KeyError');v=v.get(k)}
     else if(Array.isArray(v)&&Number.isInteger(k)){v=v.at(k);if(v===undefined)fail('IndexError')}
     else fail('TypeError')
    }else if(eat('.')){
     const attr=tokens[p++];need('(');const xs=args(')')
     if(attr==='get'&&v instanceof Map&&xs.length>=1&&xs.length<=2&&typeof xs[0]==='string')v=v.has(xs[0])?v.get(xs[0]):xs[1]??null
     else if(attr==='append'&&Array.isArray(v)&&xs.length===1){v.push(xs[0]);v=null}
     else if(attr==='copy'&&Array.isArray(v)&&!xs.length)v=v.slice()
     else fail('method')
    }else{
     const op=tokens[p],prec=new Map([['in',1],['+',2],['-',2],['*',3]]).get(op)
     if(!prec||prec<=min)break
     p++;const b=expr(prec)
     if(op==='in'&&b instanceof Map&&typeof v==='string')v=b.has(v)
     else if(op==='+'&&typeof v==='string'&&typeof b==='string'&&v.length+b.length<=8000)v+=b
     else if(op!=='in'&&Number.isSafeInteger(v)&&Number.isSafeInteger(b)){
      v=op==='+'?v+b:op==='-'?v-b:v*b
      if(!Number.isSafeInteger(v))fail('limit')
     }else fail('TypeError')
    }
   }
   return v
  }
  if(/^\s/.test(line))fail('IndentationError')
  if(tokens[1]==='='&&/^[A-Za-z_]\w*$/.test(tokens[0])){
   if(['print','None','False','True','in','if','else','class','def','for','while','import','and','or','not','return','as','with','try','except','async','await','is','pass','break','continue','from','lambda','raise','finally','elif','yield','del','assert','global','nonlocal'].includes(tokens[0]))fail()
   p=2;env.set(tokens[0],expr())
  }else expr()
  if(p!==tokens.length)fail()
 }
 return out.join('\n')
}
const paths=curriculum.course.paths
function reviewLesson(){
 const row=curriculum.course.reviews[n-1]
 return `<div class="sidebox"><b>${t('审查与迁移','Review & transfer')}</b><p>${esc(mix(row))}</p><a href="#review-lab">${t('代码审查八级训练','Eight review levels')} →</a></div>`
}
function renderCourse(id){
 const C=curriculum.course
 const titles={paths:['六条学习路线','Six study paths'],map:['知识地图','Concept map'],assistant:['编程助手 · 18 站','Coding assistant · 18 stages'],'library-guide':['核心库精读','Reading libraries'],'deep-dive':['原理拆解','Deep dives'],'review-lab':['审查训练','Review practice']}
 const courseText=(rows)=>rows.map(([label,title,refs,zhNote,enNote,source])=>`<details class="mini"><summary>${esc(t(label,title))}</summary><p>${txt(t(zhNote,enNote))}</p>${source?'<pre>'+esc(source)+'</pre>':''}<div class="map">${ids(refs)}</div></details>`).join('')
 const open=`<div class="ey">PY.READ · 1.2</div><h1>${mix(titles[id])}</h1>${headerTools()}
 <div class="crumb"><a href="#deep-dive">${t('原理拆解','Deep dives')}</a><a href="#review-lab">${t('审查训练','Review practice')}</a><a href="#map">${t('知识地图','Map')}</a><a href="#study">${t('学习记录','Study log')}</a></div>`
 let body=''
 if(id==='paths')body=paths.map(([a,b,nums],i)=>`<details class="mini" ${i===studioState.track?'open':''}><summary>0${i+1} · ${t(a,b)}　${nums.filter(j=>level(j)===3).length} / ${nums.length}</summary><div class="map">${nums.map(j=>`<a href="#${j}">${fmt(j)} · ${esc(book[j-1].title)}　<small>${labels()[level(j)]}</small></a>`).join('')}</div></details>`).join('')
 else if(id==='map'){
  body=`<p>${t('选择章节查看前置知识与直接依赖它的后续章节。','Select a chapter to see prerequisites and direct follow-ups.')}</p><select id="mapSelect" aria-label="${t('章节','Chapter')}" onchange="drawMap(+this.value)">${book.map(x=>`<option value="${x.n}">${fmt(x.n)} · ${esc(x.title)}</option>`).join('')}</select><div id="mapBody"></div>`
 }else if(id==='assistant'){
  body=`<p>${t('在仓库根目录运行，末尾数字可选 1 到 18。第 17 站可加 --gui。所有步骤默认离线。','Run from the repository root with a number from 1 to 18. Add --gui to step 17 for a window. All defaults are offline.')}</p><pre>python projects/assistant/steps.py 1</pre>`+courseText(C.stages.map((r,i)=>[fmt(i+1)+' · '+r[0],fmt(i+1)+' · '+r[1],...r.slice(2)]))+`<details class="mini"><summary>steps.py · ${t('完整源码','Full source')}</summary><pre>${esc(C.source)}</pre></details>`+`<a href="#read-projects-assistant">${t('原综合项目','Original capstone')}</a>`
 }else if(id==='library-guide'){
  body=`<h2>Pydantic v2 · 01–11</h2><details class="mini"><summary>frameworks/validated_call.py · ${t('查看完整代码','View complete example')}</summary><pre>${esc(C.pydantic)}</pre></details>`+courseText(C.libs.slice(0,11))+'<h2>'+t('按任务读库','Libraries by task')+'</h2>'+courseText(C.libs.slice(11))+`<div class="mini"><a href="#read-appendix-toolkit-md">${t('库与源码索引','Library and source index')}</a> · <a href="#read-appendix-frameworks-md">${t('框架代码','Framework code')}</a></div>`
 }else if(id==='deep-dive')body=courseText(C.deep||[])
 else if(id==='review-lab')body=courseText(C.levels||[])+multiFile()
 $('paper').innerHTML=open+body
 for(const link of $('paper').querySelectorAll('.tools a,.crumb a')){
  if(link.hash==='#'+id)link.setAttribute('aria-current','page')
 }
 if(id==='map')drawMap(studioState.map||last)
 if(id==='review-lab')openFile(studioState.file||0)
}
function drawMap(j){
 studioState.map=j;$('mapSelect').value=j
 const x=book[j-1],next=book.filter(y=>y.req?.includes(j)).map(y=>y.n)
 $('mapBody').innerHTML=`<div class="mini map"><strong>${t('先复习','Prerequisites')}</strong>${ids(x.req||[])||'—'}</div><div class="mini map"><strong>${t('当前章节','Current chapter')} · ${labels()[level(j)]}</strong>${ids([j])}<p>${x.sk.map(k=>`<a href="#${lex[k][0]}">${esc(k)} · ${esc(lex[k][1])}</a>`).join('')}</p></div><div class="mini map"><strong>${t('后续章节','Follow-ups')}</strong>${ids(next)||'—'}</div>`
}
function multiFile(){
 return `<h2>${t('跨文件追踪 · 馆规助手','Trace across files · Library assistant')}</h2><p>${t('沿 main → answer → search 找到数据来源，点击函数名跳到定义。','Follow main → answer → search. Select the named functions to jump to their definitions.')}</p><div class="wrap">${['main','agent','tools'].map((name,i)=>`<button onclick="openFile(${i})">${name}.py</button>`).join('')}</div><pre id="fileBody"></pre>`
}
function openFile(i,symbol){
 studioState.file=i
 const file=['main','agent','tools'][i],body=pages['read-projects-library-'+file+'-py'][1]
 const doc=new DOMParser().parseFromString(body,'text/html')
 const code=doc.querySelector('pre').textContent
 const dest={answer:1,propose:1,normalize:1,search:2,main:0}
 $('fileBody').innerHTML=code.split('\n').map((line,j)=>{
  const target=symbol&&line.startsWith('def '+symbol+'(')
  const html=esc(line).replace(/\b(answer|propose|normalize|search|main)\b(?=\()/g,key=>`<a style="text-decoration:underline" href="#review-lab" onclick="event.preventDefault();openFile(${dest[key]},'${key}')">${key}</a>`)
  return `<span ${target?'id="definition" class="flash"':''}>${fmt(j+1)}  ${html}</span>`
 }).join('\n')
 if(symbol)$('definition')?.scrollIntoView({block:'center'})
}
