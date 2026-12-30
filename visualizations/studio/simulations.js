// Every simulation is a deterministic local model, separate from CPython recordings.
const chip=(v,c='')=>`<span class="chip ${c}">${esc(v)}</span>`
const arrow='<span class="edge">→</span>'
const tape=(xs,k=-1)=>'<div class="tape">'+xs.map((x,j)=>chip(x,j===k?'focus':j<k?'new':'')).join(arrow)+'</div>'
const linkRow=(a,b,c='')=>`<div class="mem">${chip(a)}<span class="beam"></span>${chip(b,c)}</div>`
const meter=(label,f,v)=>`<div class="tape"><span>${esc(label)}</span><div class="meter"><i style="width:${Math.max(0,Math.min(100,100*f))}%"></i></div>${esc(v)}</div>`
const seq=(l)=>Array.from({length:l},(_,i)=>i)
const round=x=>Number(x.toFixed(3))
const mix=x=>Array.isArray(x)?t(...x):x
const output=(k,v)=>`<div class="tape">${esc(k)} ${arrow} ${chip(v,'new')}</div>`

// A box represents one object, even when several names reach it.
function memoryDiagram({history,copy,strategy,x,phase}){
 const first=phase==='start',drop=phase==='drop',changed=phase==='edit'||drop
 const two=!first&&!drop
 const shadow=history&&changed&&strategy==='new'
 const separate=shadow||(!history&&strategy!=='alias'&&two)
 const cloned=copy&&strategy==='deep'
 const separateInner=cloned&&two
 const base=history?[]:[1]
 const originalChanged=changed&&(history?!shadow:strategy==='alias'||(copy&&!cloned))
 const list=want=>'['+[...base,...(want?[x]:[])].join(', ')+']'
 const node=(left,y,width,label,state='')=>`<g class="memnode ${state}" transform="translate(${left} ${y})"><rect x="0" y="-16" width="${width}" height="32" rx="7"/><text text-anchor="middle" x="${width/2}" y="5">${esc(label)}</text></g>`
 const line=(x,y,a,b)=>`<path d="M${x} ${y} C${(x+a)/2} ${y} ${(x+a)/2} ${b} ${a-5} ${b}" marker-end="url(#arr)" pathLength="1" class="memline"/>`
 const y=two?38:73,ay=separate?38:73,by=separate?108:73
 const source=history?'a.history':'a',dest=history?'b.history':'b'
 const endX=copy?155:212
 const target=(key,edit)=>key+'  '+(copy?'[ • ]':list(edit))
 let body=node(3,y,104,history&&first?'Chat.history':source,'name')+
  line(107,y,endX,shadow?by:ay)+node(endX,ay,copy?75:155,target('A',originalChanged),originalChanged&&!copy?'changed':'')
 if(two)body+=node(3,108,104,dest,'name')+line(107,108,endX,shadow?ay:by)
 if(separate)body+=node(endX,by,copy?75:155,target('B',changed),changed&&!copy?'changed':'')
 if(copy){
  const cy=separateInner?38:73
  body+=line(230,ay,274,cy)+node(274,cy,102,'C '+list(originalChanged),originalChanged?'changed':'')
  if(separate)body+=line(230,by,274,separateInner?108:cy)
  if(separateInner)body+=node(274,108,102,'D '+list(changed),changed?'changed':'')
 }
 return `<svg viewBox="0 0 380 146" role="img" class="memory"><title>${t('名字与引用','Names and references')}</title><defs><marker id="arr" markerWidth="5" markerHeight="6" refX="4" refY="3" orient="auto"><path fill="#8ed7ff" d="M0 0L5 3 0 6Z"/></marker></defs>${body}</svg>`
}
function timeChart(spans,starts,total,tick,fault){
 const left=31,width=280,scale=width/total
 const top=24,h=top+spans.length*30
 let html=`<svg class="gantt" viewBox="0 0 396 ${h+22}" role="img"><title>${t('等待区间与时钟','Wait intervals and clock')}</title>`
 for(let i=0;i<=total;i++){
  const px=left+i*scale
  const label=i===0||i===total||i%Math.ceil(total/7)===0&&i<total-1
  html+=`<path d="M${px} ${top-4}V${h}" stroke="#315354"/>`+(label?`<text text-anchor="middle" x="${px}" y="13">${i}</text>`:'')
 }
 spans.forEach((span,j)=>{
  const start=starts[j],progress=Math.max(0,Math.min(span,tick-start))
  const issue=j===1&&fault!=='ok'&&progress===span
  const mark=tick<start?'…':progress<span?t('等待','wait'):issue?fault:'✓'
  const color=issue?'#ff9a91':progress===span?'#95e8c7':'#ffcb83'
  html+=`<g transform="translate(0 ${top+30*j})"><text x="6" y="15">${'ABCDE'[j]}</text>
   <rect x="${left+start*scale}" y="1" width="${scale*span}" height="18" rx="4" fill="#335b59"/>
   <rect x="${left+start*scale}" y="1" width="${scale*progress}" height="18" rx="4" fill="${color}"/>
   <text x="321" y="15">${mark}</text></g>`
 })
 return html+`<path d="M${left+scale*tick} ${top-6}V${h}" stroke="#9ddfff" stroke-width="2"/><text x="${left+scale*tick}" y="${h+14}" text-anchor="middle">t=${tick}</text></svg>`
}
function heatmap(probs){
 const rows=[[1,0,0],[.25,.75,0],probs]
 return `<div class="heat"><b>Q / K</b><b>A</b><b>B</b><b>C</b>${rows.map((row,i)=>'<b>'+'ABC'[i]+'</b>'+row.map((p,j)=>`<span style="background:rgba(124,235,190,${p});color:${p>.49?'#082c28':'#fff'}">${j>i?'×':round(p)}</span>`).join('')).join('')}</div><small>${t('前两行固定，当前查询为 C。× 表示未来位置。','Rows A and B are fixed. Query C is active. × masks a future key.')}</small>`
}
function simulate(kind,values){
 const steps=[],fields=[]
 function add(label,line,scene,why,out=''){
  steps.push({label:mix(label),line,scene,why:mix(why),out:String(out)})
 }
 function field(k,label,initial,opts,min,max,step){
  let v=values[k]??initial
  if(opts && !opts.some(o=>o[0]===v))v=initial
  if(!opts)v=Math.min(max,Math.max(min,+v))
  const control=opts
    ? `<select data-field="${k}">${opts.map(([id,zh,en])=>`<option value="${id}" ${v===id?'selected':''}>${esc(t(zh,en))}</option>`).join('')}</select>`
    : `<input type="range" data-field="${k}" min="${min}" max="${max}" step="${step||1}" value="${v}"><output>${v}</output>`
  fields.push(`<label>${esc(mix(label))}${control}</label>`)
  return v
 }
 const num=(key,label,v,min=1,max=8,step=1)=>field(key,label,v,null,min,max,step)
 const pick=(key,label,opts)=>field(key,label,opts[0][0],opts)
 const action=['操作','Action'], initial=['起点','Start'], result=['结果','Result']
 const two=(k,l,a,b)=>pick(k,l,[['a',...a],['b',...b]])==='a'
 const faults=(opts)=>pick('failure',['故障','Fault'],[['ok','正常','None'],...opts])

 if(kind==='score'){
  const state=pick('score',['评分字段','Score field'],[['null','显式 None','Explicit None'],['absent','缺少键','Absent'],['zero','整数 0','Integer 0'],['five','整数 5','Integer 5']])
  const has=state!=='absent',v={null:'None',zero:0,five:5,absent:0}[state]
  const record=has?'{"score": '+v+'}':'{}'
  const bad=two('guard',['计算','Compute'],['直接加 10','Add 10'],['先判断 None','Check None first'])
  add(initial,'record = '+record,linkRow('record',record),['先看键是否写入，值为 None 也占用一个键。','A stored None still occupies a key.'])
  add(['查键','Membership'],'"score" in record',linkRow('record',record)+output('in',has?'True':'False'),['in 只报告键是否存在。','Membership tests the key, independently of its value.'])
  add(['取值','Lookup'],'v = record.get("score", 0)',linkRow('v',v,'new'),has?['键存在，保留原值。','The key exists. Keep the stored value.']:['缺键才启用 0。','The missing key triggers the default.'])
  const fail=bad&&v==='None',val=fail?'TypeError':v==='None'?'None':v+10
  add(result,bad?'v + 10':'None if v is None else v + 10',linkRow('v',v)+chip(val,fail?'bad':'new'),fail?['None 不能与整数相加。改用「先判断 None」。','None cannot be added to an integer. Try the guard.']:['先约定未评分如何显示。零分本身是有效数据。','Define how to display missing scores. Zero is a valid score.'],val)
 }else if(['alias','history','copy'].includes(kind)){
  const history=kind==='history', copy=kind==='copy'
  const strategy=history?pick('method',action,[['alias','追加类列表','Append to class list'],['new','赋实例属性','Set instance attribute']]):
    pick('method',['绑定方式','Binding'],[[copy?'shallow':'alias',copy?'浅拷贝':'直接赋值',copy?'Shallow copy':'Assignment'],['deep','深拷贝','Deep copy'],[copy?'alias':'shallow',copy?'直接赋值':'浅拷贝',copy?'Assignment':'Shallow copy']])
  const x=num('item',['新增元素','New item'],3,2,9)
  const left=history?'a.history':'a'
  const diagram=phase=>memoryDiagram({history,copy,strategy,x,phase})
  const same=strategy==='alias'||(copy&&strategy==='shallow')
  const visible=history?[]:[1]
  if(same)visible.push(x)
  const printed=(copy?'[[':'[')+visible.join(', ')+(copy?']]':']')
  add(initial,history?'class Chat: history = []':copy?'a = [[1]]':'a = [1]',diagram('start'),['字母是图中对象的代号。','Letters identify objects within this diagram.'])
  const graph=changed=>diagram(changed?'edit':'bind')
  add(['建立引用','Bind names'],history?'a, b = Chat(), Chat()':({alias:'b = a',deep:'b = deepcopy(a)',shallow:'b = a.copy()'})[strategy],graph(false),strategy==='alias'?['两个名字沿箭头找到同一个列表。','Both names point to the same list.']:
   strategy==='deep'?['本例的深拷贝会复制列表及其中的嵌套列表。','Here a deep copy duplicates the list and any nested list.']:
   strategy==='shallow'?['浅拷贝只复制外层列表。若有内层列表，两条路径仍指向它。','Only the outer list is copied. Any nested list remains shared.']:['沿箭头找到两个名字实际访问的对象。','Follow both names to the objects they access.'])
  add(['修改','Change'],history&&!same?'a.history = ['+x+']':(history?left:copy?'b[0]':'b')+'.append('+x+')',graph(true),same?['写入了共享列表，另一条路径也能读到。','Both paths reach the same modified list.']:['这次修改仅影响一条路径。','Only one path sees the change.'])
  add(result,history?'print(b.history)':'print(a)',graph(true),['切换绑定方式后再次运行，对照末行。','Change the binding and replay to compare the last line.'],printed)
  if(!history)add(['解除绑定','Unbind'],'del b',diagram('drop'),['删除名字不会删除仍被 a 引用的对象。','Deleting a name leaves objects reachable via a intact.'],printed)
 }else if(kind==='loop'){
  const limit=num('limit',['次数','Count'],6,2,10), div=num('div',['除数','Divisor'],2,2,4)
  const behavior=pick('branch',['遇到余数','On remainder'],[['skip','跳过 continue','Skip · continue'],['stop','结束 break','Stop · break']])
  const items=seq(limit),kept=[]
  add(initial,'for i in range('+limit+'):',tape(items),['range 不含右端点。','range excludes the upper bound.'])
  for(const i of items){
   const skip=i%div!==0
   add(['取余','Remainder'],`if i % ${div} != 0:`,tape(items,i)+output('i % '+div,i%div),['计算余数再选分支。','Use the remainder to select a branch.'],kept.join('\n'))
   if(!skip)kept.push(i)
   const end=skip&&behavior==='stop'
   add(skip?(end?['结束','Stop']:['跳过','Skip']):['输出','Print'],skip?(end?'break':'continue'):'print(i)',tape(items,i)+output('print',kept.join(' ')),end?['break 结束整个循环。','break exits the entire loop.']:skip?['这一轮没有输出。','This iteration produces no output.']:['余数为零，记录当前元素。','Zero remainder. Record this item.'],kept.join('\n'))
   if(end)break
  }
 }else if(kind==='recursion'){
  const m=num('depth',['递归输入','Input'],4,1,7),stack=[]
  const paint=()=>'<div class="stack">'+stack.map(j=>`<span>fact(${j})</span>`).join('')+'</div>'
  for(let j=m;j>=1;j--){
   stack.push(j)
   add(['进入','Enter'],'fact('+j+')',paint(),j===1?['到达基例，直接返回 1。','The base case returns 1.']:['当前乘法等待更小的问题。','The multiplication waits for a smaller call.'])
  }
  let r=1
  for(let j=1;j<=m;j++){
   stack.pop();const expr=j===1?'return 1':'return '+j+' * '+r;r*=j
   add(['返回','Unwind'],expr,paint()+output('return',r),['这一层的返回值交给上一层。','The caller receives this return value.'],j===m?r:'')
  }
 }else if(kind==='gc'){
  const cyclic=two('cycle',['内部关系','Inner links'],['相互引用','Cycle'],['单向引用','One way'])
  const edges=linkRow('A','B')+(cyclic?linkRow('B','A'):'')
  add(initial,'root = A',linkRow('root','A')+edges,['只统计图中的强引用。','Only strong references in this diagram are counted.'])
  add(['解绑','Unbind'],'del root',edges+output('refs(A)',cyclic?1:0),['外部路径消失。现在从根还能到达 A 吗？','The outside path is gone. Is A reachable from a root?'])
  add(result,cyclic?'gc.collect()':'refs(A) == 0',chip('∅','new'),cyclic?['简化的 CPython 循环回收示意。这组对象不可达，内部引用也能被清理。','Simplified CPython cyclic collection. The isolated cycle can be reclaimed.']:['在这个无环示例中，A 释放了对 B 的引用。','In this acyclic example, A releases its reference to B.'])
 }else if(kind==='graph'||kind==='structures'){
  const shape=pick('shape',['结构','Shape'],kind==='graph'?[['graph','有向图','Graph'],['tree','二叉树','Binary tree'],['chain','链表','Linked list']]:[['queue','队列','Queue'],['stack','栈','Stack'],['chain','链表','Linked list']])
  const dfs=shape==='stack'||(kind==='graph'&&!two('order',['遍历','Traversal'],['广度优先','Breadth first'],['深度优先','Depth first']))
  const edges=shape==='graph'?[[1,2],[3],[3,4],[0],[]]:shape==='tree'?[[1,2],[3,4],[],[],[]]:[[1],[2],[3],[4],[]]
  const coords=shape==='chain'?seq(5).map(j=>[36+73*j,75]):[[185,23],[88,78],[280,78],[86,143],[268,143]]
  const q=['stack','queue'].includes(shape)?seq(5):[0],seen=new Set(q),ordered=[]
  const show=(active)=>'<svg viewBox="0 0 370 166" role="img"><title>'+esc(shape)+'</title><defs><marker id="tip" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path fill="#8bc8be" d="M0 0L6 3 0 6Z"/></marker></defs>'+
   edges.map((row,i)=>row.map(j=>{const [x,y]=coords[i],[a,b]=coords[j],r=19/Math.hypot(x-a,y-b)
    return `<path d="M${x} ${y} L${a+(x-a)*r} ${b+(y-b)*r}" stroke="#8bc8be" stroke-width="2" marker-end="url(#tip)"/>`}).join('')).join('')+
   coords.map(([x,y],j)=>`<circle cx="${x}" cy="${y}" r="16" fill="${active===j?'#ffcb83':seen.has(j)?'#a4ecc8':'#8cb5be'}"/><text x="${x}" y="${y+5}" text-anchor="middle" font-size="15" fill="#123">${'ABCDE'[j]}</text>`).join('')+'</svg>'+output(dfs?'stack':'queue',q.map(j=>'ABCDE'[j]).join(' ')||'∅')
  add(initial,dfs?'pop()':'popleft()',show(-1),['绿色标出已经发现的节点。','Green marks discovered nodes.'])
  while(q.length){
   const x=dfs?q.pop():q.shift();ordered.push('ABCDE'[x])
   for(const kid of edges[x])if(!seen.has(kid)){seen.add(kid);q.push(kid)}
   add(['访问','Visit'],'visit('+'ABCDE'[x]+')',show(x),dfs?['取最后放入的节点。','Take the most recently added node.']:['取最早放入的节点，已发现的邻居不重复入队。','Take the oldest node. Never enqueue a discovered neighbor twice.'],ordered.join(' → '))
  }
 }else if(kind==='time'){
  const waits=num('delay',['等待时长','Wait'],4,1,8),tasks=num('tasks',['任务数','Tasks'],3,2,5)
  const par=two('par',['调度','Schedule'],['异步','Async'],['串行','Serial'])
  const f=faults([['cancel','取消 B','Cancel B'],['timeout','B 超时','B times out']])
  const durations=seq(tasks).map(j=>j===1&&f!=='ok'?Math.min(waits,1):waits)
  const starts=durations.map((_,j)=>par?0:durations.slice(0,j).reduce((a,b)=>a+b,0))
  const total=Math.max(...durations.map((v,j)=>v+starts[j]))
  for(let tick=0;tick<=total;tick++){
   const drawing=timeChart(durations,starts,total,tick,f)
   add(['时钟','Clock'],'t = '+tick,drawing,['简化的纯等待模型。各任务独立处理取消或超时，忽略调度开销。','A wait-only model. Tasks handle cancellation and timeouts independently. Scheduling costs are omitted.'],tick===total?'T = '+total:'')
  }
 }else if(kind==='race'){
  const locked=!two('lock',['写入方式','Mode'],['无锁','Unlocked'],['互斥','Mutex'])
  let total=0;const local={}
  for(const job of (locked?['Ar','Aw','Br','Bw']:['Ar','Br','Aw','Bw'])){
   const [key,op]=job
   if(op==='r')local[key]=total
   else total=local[key]+1
   add(key,op==='r'?'tmp = total':'total = tmp + 1',linkRow('A',local.A??'–')+linkRow('B',local.B??'–')+output('total',total),['比较每次写入所用的局部副本。','Compare the local snapshots used for each write.'],total)
  }
 }else{
  simulateSystems(kind,{add,num,pick,two,faults,initial,result})
 }
 if(!steps.length)throw Error('Unknown simulation '+kind)
 return {steps,fields:fields.join('')}
}
function simulateSystems(kind,{add,num,pick,two,faults,initial,result}){
 if(kind==='http'||kind==='socket'){
  const socket=kind==='socket'
  const f=faults([['dns','域名错误','DNS error'],['drop','连接失败','Connection failed'],['timeout','超时','Timeout'],['404','找不到资源','Not found'],['500','服务器错误','Server error'],['json','无效 JSON','Invalid JSON']])
  const latency=num('delay',['延迟 ms','Delay ms'],200,100,1000,100)
  const retries=num('retry',['重试上限','Retry cap'],1,0,2)
  const names=['GET','DNS','TCP','TLS',socket?'Upgrade':'HTTP',socket?'Frame':'Status','JSON']
  for(let attempt=0;attempt<=retries;attempt++){
   let again=false
   for(const [i,step] of names.entries()){
    const err=i===1&&f==='dns'||i===2&&f==='drop'||i===4&&(f==='timeout'||latency>800)||i===5&&['404','500'].includes(f)||i===6&&f==='json'
    const msg=err?(latency>800&&i===4?'timeout':f):i===5?(socket?'101 → data':'200'):'✓'
    const reason=[['先构造请求，尚未发送。','Prepare a request locally.'],['域名解析为地址。','Resolve the host.'],['建立传输连接。','Open a transport connection.'],['协商加密连接。','Negotiate the secure channel.'],['本实验超时设为 800 ms。','This model uses an 800 ms deadline.'],socket?['升级成功后双向传递数据帧。','After upgrade, frames travel in both directions.']:['检查状态码后再处理正文。','Inspect status before decoding.'],['状态码不保证正文格式正确。','A success code cannot guarantee valid JSON.']][i]
    again=err&&['timeout','500'].includes(msg)&&attempt<retries
    add(step,'#'+(attempt+1)+' · '+step,tape(names,i)+chip(msg,err?'bad':'new')+meter('ms',latency/1000,latency),t(...reason)+(again?t(' 仅重试此只读演示。',' Retry this read-only demo.'):''),err?msg:i===6?'{"ok": true}':'')
    if(err)break
   }
   if(!again)break
  }
 }else if(kind==='stream'||kind==='sse'){
  const sse=kind==='sse',len=num('size',['每块字节','Bytes per chunk'],6,2,14)
  const end=two('end',['结尾','End'],['完整','Complete'],['截断','Truncated'])
  const sep=sse?'\n\n':'\n',head=sse?'data: ':''
  const bytes=new TextEncoder().encode(head+'{"n":"π"}'+sep+head+'{"n":2}'+(end?sep:''))
  let buf=[],messages=[]
  const view=()=>linkRow('buffer',buf.map(n=>n.toString(16).padStart(2,'0')).join(' ')||'∅')+output('events',messages.length)
  for(let i=0;i<bytes.length;i+=len){
   const batch=Array.from(bytes.slice(i,i+len));buf.push(...batch)
   add(['接收','Receive'],'buffer += '+batch.length+' B',view(),['缓冲区显示十六进制字节。π 可能横跨两块。','Hex bytes in the buffer. The π character can span two chunks.'],messages.join('\n'))
   let cut
   while((cut=buf.findIndex((n,j)=>n===10&&(!sse||buf[j+1]===10)))>=0){
    const row=new TextDecoder('utf-8',{fatal:true}).decode(new Uint8Array(buf.splice(0,cut+sep.length))).trim().slice(head.length)
    messages.push(JSON.stringify(JSON.parse(row)))
    add(['提交事件','Emit event'],sse?'data: … ↵↵':'JSON ↵',view(),sse?['此处只模拟单个 data 字段和 LF 空行。','This model handles one data field and LF blank lines.']:['每个换行结束一条 JSON。余量留在缓冲区。','Each LF ends one JSON record. Keep any remaining bytes.'],messages.join('\n'))
   }
  }
  add(result,'EOF',view(),buf.length?['本实验只提交已分隔的完整记录。','Only delimited records are committed here.']:['所有消息均已提交。','All events were committed.'],messages.join('\n'))
 }else if(kind==='index'){
  const key=num('key',['查找编号','Find ID'],6,1,9),binary=two('plan',['执行计划','Plan'],['有序索引','Sorted index'],['逐行扫描','Table scan'])
  const keys=[1,2,4,5,6,7,9]
  let lo=0,hi=keys.length-1,found=false,reads=0
  while(lo<=hi){
   const at=binary?Math.floor((lo+hi)/2):lo
   reads++;found=keys[at]===key
   add(['比较','Compare'],`id = ?  [${key}]`,tape(keys,at)+output('reads',reads),['用有序数组演示查找范围。实际数据库可能访问多层索引页。','A sorted array illustrates narrowing the search. Databases may traverse index pages.'],found?'row '+key:'')
   if(found)break
   if(!binary||keys[at]<key)lo=at+1
   else hi=at-1
  }
  add(result,'SELECT … WHERE id = ?',output('reads',reads),['对照两种计划的比较次数。','Compare how many keys each plan examined.'],found?'row '+key:'∅')
 }else if(kind==='tx'||kind==='lock'){
  const lock=kind==='lock'
  const commit=two('commit',['事务 A','Transaction A'],['提交','Commit'],['回滚','Rollback'])
  const show=(a,b)=>linkRow('A',a)+linkRow('B',b)
  add(initial,'BEGIN',show('∅','∅'),['演示两个会话与唯一键。','Two sessions share a unique constraint.'])
  add(['暂存','Stage'],'A: INSERT id=7',show(7,'∅'),['本例的 B 看不到未提交写入。','B cannot see uncommitted changes in this model.'])
  if(lock)add(['等待','Wait'],'B: INSERT id=7',show(7,'…'),['采用等待式冲突处理。不同数据库可能直接报忙。','Here the writer waits. Some engines report busy instead.'])
  add(result,commit?'A: COMMIT':'A: ROLLBACK',show(commit?7:'∅',lock?(commit?'UNIQUE':'INSERT 7'):commit?7:'∅'),lock?['A 提交后 B 会遇到重复键。A 回滚后 B 可以写入。','A commit makes the key conflict. A rollback lets B insert.']:['再读一次，比较事务前后的可见值。','Read again to compare visibility.'],lock?(commit?'UNIQUE':'INSERT 7'):commit?'7':'∅')
 }else if(['tokens','window','embed','cache'].includes(kind)){
  const limit=num('window',['窗口长度','Window'],4,2,7)
  const coarse=two('token',['词表','Vocabulary'],['词块','Chunks'],['字符','Characters'])
  const reuse=kind==='cache'&&two('reuse',['历史计算','Prior work'],['复用 KV','Cache KV'],['重新计算','Recompute'])
  const tokens=coarse?['to','ol',' ','to','ol','s']:Array.from('tool tools')
  const vocab=[...new Set(tokens)],ids=tokens.map(x=>vocab.indexOf(x))
  let cost=0
  add(initial,'"tool tools"',tape(tokens.map(x=>x===' '?'␣':x)),['教学词表按首次出现顺序编号。真实模型有固定分词器。','IDs here follow first occurrence. Real models use a fixed tokenizer.'])
  ids.forEach((id,i)=>{
   const view=ids.slice(Math.max(0,i-limit+1),i+1)
   cost+=reuse?1:view.length
   const vec=[round(Math.sin(id)),round(Math.cos(id))]
   add(['查表','Lookup'],'token['+i+'] → '+id,tape(view,view.length-1)+linkRow(JSON.stringify(vocab[id]),'E['+id+'] = ['+vec+']')+meter('window',view.length/limit,view.length+'/'+limit)+(kind==='cache'?output('K/V rows',cost):''),kind==='cache'?['只统计新增键值行，采用简化滑动窗口。即使复用缓存，注意力仍需读取历史。','Counting projected rows in a sliding window. Cached attention still reads prior keys and values.']:['相同编号查到相同的示意向量。窗口只保留最近的编号。','Equal IDs retrieve the same sample vector. Only recent IDs stay in the window.'],view.join(' '))
  })
 }else if(kind==='attention'||kind==='temp'){
  const attention=kind==='attention',temp=num('temp',['温度','Temperature'],1,0.2,2,0.2)
  const k=num('weight',attention?['第二项得分','Second score']:['第二项 logit','Second logit'],2,0,4)
  const scores=[1,k,0],weights=scores.map(x=>Math.exp((x-Math.max(...scores))/temp))
  const probs=weights.map(x=>x/weights.reduce((a,b)=>a+b))
  const names=['A','B','C']
  add(initial,'scores / T',tape(scores.map(x=>round(x/temp))),['三个候选共享一个温度。','Three scores share one temperature.'])
  const plot=attention?heatmap(probs):probs.map((p,i)=>meter(names[i],p,round(100*p)+'%')).join('')
  add(['归一化','Normalize'],'softmax(scores / T)',plot,['每项取指数再除以总和。降低温度通常放大得分差异。','Divide exponentials by their sum. Lower temperatures sharpen unequal scores.'])
  if(attention){
   const vals=[2,8,1]
   let sum=0
   vals.forEach((x,i)=>{
    sum+=x*probs[i]
    add(['加权','Mix'],'p['+i+'] × '+x,plot+tape(vals,i),['把一个查询对三个位置的权重乘以各自的标量值并累加。','Accumulate the weighted scalar values at three positions for one query.'],round(sum))
   })
  }else{
   const r=num('draw',['抽样点','Draw'],0.65,0,0.99,0.01)
   const winner=r<probs[0]?0:r<probs[0]+probs[1]?1:2
   add(result,'u = '+r,plot+tape(names,winner),['沿累积概率定位抽样点。最大概率的候选也可能落选。','Locate the draw in the cumulative distribution. The most probable token need not win.'],names[winner])
  }
 }else if(kind==='vector'){
  const deg=num('angle',['方向 °','Angle °'],45,0,180,5),len=num('norm',['长度','Length'],2,1,3)
  const x=Math.cos(deg*Math.PI/180),y=Math.sin(deg*Math.PI/180)
  const svg=`<svg viewBox="0 0 320 175"><title>u, v</title><path d="M0 150H320M160 0V175" stroke="#507578"/><path d="M160 150h102" stroke="#9dfcd8" stroke-width="4"/><path d="M160 150l${len*43*x} ${-len*43*y}" stroke="#ffcb83" stroke-width="4"/><circle cx="${160+len*43*x}" cy="${150-len*43*y}" r="5" fill="#ffcb83"/></svg>`
  add(initial,'u = (1, 0)',svg,['绿色是参考方向，橙色向量可以旋转和缩放。','Green is the reference direction. Rotate and scale the orange vector.'])
  add(result,'cos = dot / (|u| |v|)',svg+output('dot',round(x*len)),['长度改变点积。夹角不变时余弦相似度不变。','Scaling changes the dot product but leaves cosine similarity unchanged.'],round(x))
 }else if(kind==='agent'){
  const f=faults([['invalid','参数错误','Bad argument'],['denied','拒绝审批','Denied'],['tool','工具失败','Tool error'],['repeat','重复调用','Repeated call'],['context','上下文超长','Context overflow']])
  const budget=num('budget',['轮次上限','Turn limit'],3,1,5)
  const names=['Plan','Validate','Approve','Call','Observe','Stop']
  const events=[]
  const emit=(j,body,note,flag=false)=>{
   events.push(body)
   const units=events.join(' ').trim().split(/\s+/).length
   add(names[j],body,tape(names,j)+output('context ≈',units+' tokens')+chip(body,flag?'bad':'new'),note,events.join('\n'))
  }
  for(let turn=1;turn<=budget;turn++){
   emit(0,'#'+turn+' · lookup({"id":'+(f==='invalid'?'"?"':'7')+'})',['模型仅给出提议。用空白分词估计本例上下文。','The model only proposes. Context size here counts whitespace-separated units.'])
   if(f==='context'){emit(5,'context overflow',['缩短上下文后再规划。','Shorten context before planning again.'],true);break}
   if(f==='invalid'){emit(1,'TypeError',['id 应为整数，工具没有执行。','An integer ID is required. The tool did not run.'],true);break}
   emit(1,'id: int ✓',['宿主检查工具名和参数。','The host validates the name and arguments.'])
   if(f==='denied'){emit(2,'DENIED',['拒绝后停止，不得跳过审批。','Denied. Stop at the gate.'],true);break}
   emit(2,'approved: lookup(7)',['只允许本次查询。','Permission applies to this lookup only.'])
   emit(3,'lookup(7)',['调用的是本地固定样本。','The tool reads a local fixture.'])
   emit(4,f==='tool'?'LookupError':'R7: ready',['结果与请求号一同回填。','Pair the observation with the request.'],f==='tool')
   if(f!=='repeat'){emit(5,f==='tool'?'stop: tool error':'answer: ready',['失败时保留错误信息，不编造回答。','On failure report the error without inventing an answer.']);break}
   if(turn===budget)emit(5,'budget exhausted',['轮次已用完。重复请求也应计入预算。','Repeated requests consume the same budget.'],true)
  }
 }else if(kind==='rag'){
  const size=num('size',['块长','Chunk size'],4,2,7),over=num('over',['重叠','Overlap'],1,0,size-1)
  const top=num('top','Top-K',2,1,5),min=num('min',['阈值','Threshold'],0.5,0,1,0.1),cap=num('cap',['上下文词数','Word budget'],7,2,16)
  const words='return books at desk weekend return via kiosk after hours library closed'.split(' '),query=['weekend','return','kiosk']
  const chunks=[]
  for(let i=0;i<words.length;i+=size-over){
   const w=words.slice(i,i+size),score=query.filter(q=>w.includes(q)).length/3
   chunks.push({i,w,score})
   if(i+size>=words.length)break
  }
  const table=xs=>xs.map(c=>meter('#'+c.i+' '+c.w.join(' '),c.score,round(c.score))).join('')
  add(['切分','Split'],'step = '+(size-over),table(chunks),['编号是起始词位置。重复区域有助于保留跨块短语。','IDs are word offsets. Overlap can preserve boundary phrases.'])
  const ranked=chunks.slice().sort((a,b)=>b.score-a.score).slice(0,top)
  add(['打分','Rank'],query.join(' '),table(ranked),['用三个查询词的命中比例示意检索，未调用嵌入模型。','Score by query-word coverage. No embedding service is involved.'])
  const selected=ranked.filter(c=>c.score>=min).sort((a,b)=>Number(b.w.join(' ').includes('weekend return'))-Number(a.w.join(' ').includes('weekend return')))
  add(['重排','Rerank'],'score ≥ '+min,table(selected)||chip('∅','bad'),['优先保留连续短语 weekend return。','Prefer the exact phrase weekend return.'])
  let left=cap;const context=selected.filter(c=>{if(c.w.length>left)return false;left-=c.w.length;return true})
  add(result,'context ≤ '+cap,table(context)||chip('∅','bad'),['整块装入预算，证据不足时不推断答案。','Pack whole chunks only. Abstain without sufficient evidence.'],context.map(c=>'#'+c.i+' '+c.w.join(' ')).join('\n')||'∅')
 }else if(kind==='mcp'){
  const f=faults([['unknown','未知编号','Unknown ID'],['dup','重复编号','Duplicate ID']])
  const pending=new Map([[1,'read'],[2,'list']])
  const show=()=>Array.from(pending,([id,tool])=>linkRow(id,tool)).join('')||chip('∅')
  add(initial,'pending = {1, 2}',show(),['假定会话已初始化，现有两个待处理请求。','Two calls are pending on an initialized session.'])
  for(const id of [2,f==='dup'?2:f==='unknown'?3:1]){
   const dest=pending.get(id)
   pending.delete(id)
   add(['响应','Reply'],'id = '+id,show()+output('route',dest??'∅'),['按编号匹配并移除已消费的请求。未知或重复响应不能交给另一位调用者。','Remove matched IDs. Never deliver an unknown or duplicate reply to another caller.'],dest??'reject')
  }
 }else if(kind==='patch'){
  const upper=num('upper',['候选上界','Upper bound'],4,2,5),ok=!two('approve',['审批','Approval'],['等待复核','Review'],['批准该候选','Approve this candidate'])
  const tests=seq(5),expected=x=>x>=1&&x<=3
  const draw=(f,i)=>'<div class="tape">'+tests.map(x=>chip(x+' '+(x>i?'·':f(x)===expected(x)?'✓':'×'),x>i?'':f(x)===expected(x)?'new':'bad')).join('')+'</div>'
  add(initial,'1 <= n < 3',draw(x=>x>=1&&x<3,4),['需求允许 1 到 3，原实现漏掉 3。','The contract includes 1 through 3. The original misses 3.'])
  const check=x=>x>=1&&x<=upper
  for(const i of tests)add(['测试','Test'],'1 <= '+i+' <= '+upper,draw(check,i),['输入 '+i+'，预期 '+(expected(i)?'True':'False')+'，实际 '+(check(i)?'True':'False')+'。'+(expected(i)===check(i)?'结果一致。':'此用例否决候选。'),'Input '+i+'. Expected '+(expected(i)?'True':'False')+', got '+(check(i)?'True':'False')+'. '+(expected(i)===check(i)?'Match.':'This case rules out the candidate.')],check(i)?'True':'False')
  add(result,'review(diff)',draw(check,4),['测试通过和审批通过是两个独立条件。此处没有文件写入。','Tests and approval are separate gates. No file is written.'],!tests.every(x=>check(x)===expected(x))?'FAIL':ok?'APPROVED · demo':'REVIEW')
 }
}
