(function(){
'use strict';
var SUG=/*SUG*/[];
var NEEDS=/*NEEDS*/[];
var LOCKED=/*LOCKED*/[];
var TITLE=/*TITLE*/"";
var LS=/*LSKEY*/"copy-review-v1";
var isLocked=function(id){return LOCKED.indexOf(id)>=0};
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var byId={};SUG.forEach(function(s){byId[s.id]=s});
var st={};          // decisions: id -> {status,note,by,at}
var ans={};         // answers to questions: id -> {text,by,at}
var signoff=null;
var db=null,user=null,me='',canWrite=null,dbLive=false,filter='all',names={};
var seen=false;
try{var raw=JSON.parse(localStorage.getItem(LS)||'{}');st=raw.st||{};ans=raw.ans||{}}catch(e){}
function saveLocal(){try{localStorage.setItem(LS,JSON.stringify({st:st,ans:ans}))}catch(e){}}
function status(id){if(isLocked(id))return 'accepted';return (st[id]&&st[id].status)||'pending'}
function el(tag,attrs,kids){var n=document.createElement(tag);for(var k in (attrs||{})){if(k==='text')n.textContent=attrs[k];else if(k==='class')n.className=attrs[k];else n.setAttribute(k,attrs[k])}(kids||[]).forEach(function(c){if(c)n.appendChild(c)});return n}
function fmt(t){try{return new Date(t).toLocaleDateString(undefined,{month:'short',day:'numeric'})}catch(e){return ''}}
function who(id){return id?(names[id]||'A reviewer'):'A reviewer'}
function counts(){var c={pending:0,accepted:0,rejected:0};SUG.forEach(function(s){if(!isLocked(s.id))c[status(s.id)]++});return c}

/* ---------- apply state to the page ---------- */
function apply(){
  $$('.sg').forEach(function(n){var i=n.getAttribute('data-sg');n.setAttribute('data-st',isLocked(i)?'locked':status(i))});
  var c=counts(),total=SUG.filter(function(x){return !isLocked(x.id)}).length,done=c.accepted+c.rejected;
  $('#rv-prog').textContent=done+' of '+total+' decided, '+c.pending+' pending';
  $('#rv-meter').style.width=(100*done/total)+'%';
  var b=$('#rv-signbtn');
  b.disabled=!!signoff?false:c.pending>0;
  b.textContent=signoff?'Reopen review':(armSign?'Click again to approve':'Approve this page');
  b.className='rv-btn '+(signoff?'':'pri');
  b.title=signoff?'':(c.pending>0?'Decide every suggestion first':'');
  var sg=$('#rv-signed');
  if(signoff){sg.hidden=false;sg.textContent='Approved by '+who(signoff.by)+' on '+fmt(signoff.at)+'. '+(signoff.accepted||0)+' changes accepted, '+(signoff.rejected||0)+' rejected.'}else sg.hidden=true;
  var note=$('#rv-note');
  if(dbLive&&canWrite!==false){note.hidden=true}
  else{note.hidden=false;note.textContent=(db&&canWrite===false)?'You have view access, so your choices stay on this device. Ask the person who sent you this page for Contributor access so your choices save for everyone.':'Your choices stay on this device because shared saving is not available here. Use Copy summary in the scorecard to send them back.'}
  renderList();
  var cnt=$('#rv-count');if(cnt)cnt.textContent=String(c.pending);
}

/* ---------- decisions ---------- */
function decide(id,newStatus,note){
  if(isLocked(id))return;
  var prev=st[id]||{};
  var rec={status:newStatus||prev.status||'pending',note:(note===undefined?prev.note:note)||'',by:me,at:Date.now()};
  if(rec.status==='pending'&&!rec.note)delete st[id];else st[id]=rec;
  saveLocal();apply();
  if(db&&canWrite!==false){
    var p=st[id]?db.doc('decisions/'+id).set(st[id]):db.doc('decisions/'+id).delete();
    Promise.resolve(p).catch(function(){dbLive=false;apply()});
  }
}
function bulk(s){SUG.forEach(function(x){if(!isLocked(x.id)&&status(x.id)==='pending')decide(x.id,s)})}

/* ---------- list drawer ---------- */
function plain(h){return h}
function renderList(){
  var list=$('#rv-list');if(!list)return;
  var ae=document.activeElement;
  if(ae&&list.contains(ae)&&ae.tagName==='TEXTAREA')return;
  var c=counts();
  $$('.rv-chips button').forEach(function(b){var f=b.getAttribute('data-f');b.setAttribute('aria-pressed',f===filter?'true':'false');var n=f==='all'?SUG.length:c[f];b.textContent=b.getAttribute('data-l')+' '+n});
  list.textContent='';
  SUG.forEach(function(s){
    var sx=status(s.id);if(filter!=='all'&&(isLocked(s.id)||sx!==filter))return;
    var r=st[s.id]||{};
    var diff=el('div',{class:'rv-diff'});
    if(s.old)diff.appendChild(el('div',{class:'o',text:s.old}));
    if(s.new)diff.appendChild(el('div',{class:'n',text:s.new}));
    if(!s.new&&s.mode==='delete')diff.appendChild(el('div',{class:'n',text:'Remove this text.'}));
    var acts=el('div',{class:'rv-acts'});
    var lk=isLocked(s.id);
    if(lk){acts.appendChild(el('span',{class:'rv-reason',text:'Required by the house rules. No decision needed.'}))}
    else if(sx==='pending'){
      var a=el('button',{type:'button',class:'a','data-a':'accept',text:'Accept'});
      var rj=el('button',{type:'button',class:'r','data-a':'reject',text:'Reject'});
      acts.appendChild(a);acts.appendChild(rj);
    }else if(!lk)acts.appendChild(el('button',{type:'button','data-a':'reset',text:'Undo'}));
    if(!s.meta)acts.appendChild(el('button',{type:'button','data-a':'go',text:'Show on page'}));
    var ta=lk?null:el('textarea',{'data-note':s.id,placeholder:'Add a note (optional)','aria-label':'Note for '+s.where});
    if(ta)ta.value=r.note||'';
    var by=el('div',{class:'rv-by',text:(sx==='pending'||lk)?'':(sx==='accepted'?'Accepted':'Rejected')+' by '+who(r.by)+' on '+fmt(r.at)});
    var it=el('article',{class:'rv-item','data-id':s.id},[
      el('div',{class:'rv-top'},[el('span',{class:'rv-tag',text:s.tag}),el('span',{class:'rv-where',text:s.where}),el('span',{class:'rv-badge '+(lk?'locked':sx),text:lk?'Required':(sx==='pending'?'Pending':(sx==='accepted'?'Accepted':'Rejected'))})]),
      el('p',{class:'rv-reason',text:s.reason}),diff,acts,ta,by]);
    list.appendChild(it);
  });
  if(!list.firstChild)list.appendChild(el('p',{class:'rv-reason',text:'Nothing here.'}));
}

/* ---------- scorecard needs ---------- */
function renderNeeds(){
  var box=$('#rv-needs');if(!box)return;
  var ae=document.activeElement;if(ae&&box.contains(ae)&&ae.tagName==='TEXTAREA')return;
  box.textContent='';
  NEEDS.forEach(function(n){
    var a=ans[n.id]||{};
    var ta=el('textarea',{'data-ans':n.id,placeholder:'Your answer or decision','aria-label':'Answer: '+n.q});
    ta.value=a.text||'';
    box.appendChild(el('div',{class:'rv-need'},[el('b',{text:n.q}),el('p',{text:n.why}),ta]));
  });
}
function saveAnswer(id,text){
  ans[id]={text:text,by:me,at:Date.now()};saveLocal();
  if(db&&canWrite!==false){Promise.resolve(db.doc('answers/'+id).set(ans[id])).catch(function(){})}
}

/* ---------- sign off ---------- */
var armSign=false,armTimer=0;
function onSign(){
  if(signoff){
    signoff=null;saveLocal();apply();
    if(db&&canWrite!==false)Promise.resolve(db.doc('meta/signoff').delete()).catch(function(){});
    return;
  }
  if(counts().pending>0)return;
  if(!armSign){armSign=true;apply();clearTimeout(armTimer);armTimer=setTimeout(function(){armSign=false;apply()},4000);return}
  armSign=false;var c=counts();
  signoff={status:'approved',by:me,at:Date.now(),accepted:c.accepted,rejected:c.rejected};
  apply();
  if(db&&canWrite!==false)Promise.resolve(db.doc('meta/signoff').set(signoff)).catch(function(){dbLive=false;apply()});
}

/* ---------- summary text ---------- */
function summary(){
  var c=counts(),L=[TITLE,'Accepted '+c.accepted+', rejected '+c.rejected+', pending '+c.pending,''];
  SUG.forEach(function(s){
    var x=status(s.id),r=st[s.id]||{};
    L.push('['+(isLocked(s.id)?'REQUIRED':x.toUpperCase())+'] '+s.tag+' | '+s.where);
    if(r.note)L.push('   Note: '+r.note);
  });
  var a=Object.keys(ans).filter(function(k){return ans[k].text});
  if(a.length){L.push('','Answers');a.forEach(function(k){var n=NEEDS.filter(function(x){return x.id===k})[0];L.push('- '+(n?n.q:k)+': '+ans[k].text)})}
  return L.join('\n');
}
function copyText(t,btn){
  var done=function(ok){var o=btn.textContent;btn.textContent=ok?'Copied':'Copy failed';setTimeout(function(){btn.textContent=o},1600)};
  try{navigator.clipboard.writeText(t).then(function(){done(true)},function(){done(false)})}catch(e){done(false)}
}

/* ---------- events ---------- */
function setView(v){document.body.setAttribute('data-view',v);$$('.rv-seg button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-v')===v?'true':'false')})}
function openDrawer(open){$('#rv-drawer').hidden=!open;$('#rv-listbtn').setAttribute('aria-expanded',open?'true':'false')}
function openModal(open){$('#rv-modal').hidden=!open;if(open){renderNeeds();$('#rv-modal .rv-x').focus()}else $('#rv-scorebtn').focus()}
function goTo(id){
  var n=$('.sg[data-sg="'+id+'"]');if(!n)return;
  if(document.body.getAttribute('data-view')!=='suggest')setView('suggest');
  n.scrollIntoView({block:'center'});
  var t=n.querySelector('.sg-old,.sg-new');var o=t||n;
  o.style.outline='3px solid #D4821A';o.style.outlineOffset='3px';
  setTimeout(function(){o.style.outline='';o.style.outlineOffset=''},1800);
}
var armBulk='';
document.addEventListener('click',function(e){
  var t=e.target;
  var cb=t.closest&&t.closest('.sg-ctl button');
  if(cb){var g=cb.closest('.sg');var id=g.getAttribute('data-sg');var a=cb.getAttribute('data-a');
    decide(id,a==='accept'?'accepted':a==='reject'?'rejected':'pending');return}
  var ib=t.closest&&t.closest('.rv-item [data-a]');
  if(ib){var iid=ib.closest('.rv-item').getAttribute('data-id');var ia=ib.getAttribute('data-a');
    if(ia==='go')goTo(iid);else decide(iid,ia==='accept'?'accepted':ia==='reject'?'rejected':'pending');return}
  var vb=t.closest&&t.closest('.rv-seg button');if(vb){setView(vb.getAttribute('data-v'));return}
  var fc=t.closest&&t.closest('.rv-chips button');if(fc){filter=fc.getAttribute('data-f');renderList();return}
  var bk=t.closest&&t.closest('[data-bulk]');
  if(bk){var s=bk.getAttribute('data-bulk');
    if(armBulk===s){armBulk='';bulk(s==='acc'?'accepted':'rejected');$$('[data-bulk]').forEach(function(b){b.textContent=b.getAttribute('data-t')})}
    else{armBulk=s;var n=counts().pending;bk.textContent='Click again to '+(s==='acc'?'accept':'reject')+' '+n;setTimeout(function(){if(armBulk===s){armBulk='';bk.textContent=bk.getAttribute('data-t')}},4000)}
    return}
  if(t.closest&&t.closest('#rv-listbtn')){openDrawer($('#rv-drawer').hidden);return}
  if(t.closest&&t.closest('#rv-drawer .rv-x')){openDrawer(false);return}
  if(t.closest&&t.closest('#rv-scorebtn')){openModal(true);return}
  if(t===$('#rv-modal')||(t.closest&&t.closest('#rv-modal .rv-x'))){openModal(false);return}
  if(t.closest&&t.closest('#rv-signbtn')){onSign();return}
  var cp=t.closest&&t.closest('#rv-copy');if(cp){copyText(summary(),cp);return}
});
document.addEventListener('change',function(e){
  var t=e.target;
  if(t.matches&&t.matches('textarea[data-note]')){decide(t.getAttribute('data-note'),undefined,t.value);return}
  if(t.matches&&t.matches('textarea[data-ans]')){saveAnswer(t.getAttribute('data-ans'),t.value)}
});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){if(!$('#rv-modal').hidden)openModal(false);else if(!$('#rv-drawer').hidden)openDrawer(false)}});

/* ---------- shared storage (db) ---------- */
async function connect(){
  try{user=await claude.use('user')}catch(e){user=null}
  if(user){
    try{me=(await user.id())||''}catch(e){}
    try{canWrite=await user.can('data.write')}catch(e){canWrite=null}
  }
  try{db=await claude.use('db')}catch(e){db=null}
  if(!db){apply();return}
  var gotFirst=false;
  var timer=setTimeout(function(){if(!gotFirst){dbLive=false;apply()}},10000);
  db.collection('decisions').onSnapshot(function(snap){
    gotFirst=true;clearTimeout(timer);dbLive=true;
    var next={};snap.docs.forEach(function(d){if(byId[d.id]){var v=d.data();next[d.id]={status:v.status,note:String(v.note||''),by:v.by||'',at:v.at||0}}});
    st=next;saveLocal();resolveNames();apply();
  },function(){dbLive=false;apply()});
  db.doc('meta/signoff').onSnapshot(function(s){signoff=s.exists?s.data():null;resolveNames();apply()},function(){});
  db.collection('answers').onSnapshot(function(snap){
    var next={};snap.docs.forEach(function(d){next[d.id]={text:String(d.data().text||''),by:d.data().by||'',at:d.data().at||0}});
    ans=next;renderNeeds();
  },function(){});
}
async function resolveNames(){
  if(!user)return;
  var ids={};Object.keys(st).forEach(function(k){if(st[k].by)ids[st[k].by]=1});if(signoff&&signoff.by)ids[signoff.by]=1;
  var arr=Object.keys(ids).filter(function(i){return !names[i]});if(!arr.length)return;
  try{var ps=await user.profiles(arr);arr.forEach(function(i){var p=ps&&ps[i];names[i]=(p&&p.name)||'A reviewer'});apply()}catch(e){}
}

setView('suggest');apply();connect();
})();
