// Both web and offline editions use the same local records and routes.
const sectionNames = {overview:'Overview',atlas:'Phenomena',rank:'Rankings',ideas:'Hypotheses',market:'Commercial cases',
    models:'Simulations',bench:'Experiments',methods:'Theory and methods',lean:'Lean proofs',review:'Critical review',
    report:'Research findings',sources:'Sources and code'};
function closeMenus(){
  for (const key of ['more','menu']) $('#'+key).setAttribute('aria-expanded','false');
  $('#nav').classList.remove('open');
}
$('#menu').onclick=()=>$('#menu').setAttribute('aria-expanded',$('#nav').classList.toggle('open'));
$('#more').onclick=()=>$('#more').setAttribute('aria-expanded',$('#more').getAttribute('aria-expanded')!=='true');
document.addEventListener('click',e=>{if(!e.target.closest('#nav,#menu')||e.target.closest('#nav a'))closeMenus()});
function pageHeader(k){
  closeMenus();
  const first=k==='overview';
  document.body.classList.toggle('landing',first);
  document.title=(first?'Electricity beyond AC & DC':sectionNames[k])+' · Field Notes';
  $$('#nav a').forEach(el=>{
    if(el.hash==='#'+k)el.setAttribute('aria-current','page');else el.removeAttribute('aria-current')
  });
  $('#top').innerHTML=first?'':'<div class="crumb"><a href="#overview">Overview</a><span>/</span>'+sectionNames[k]+'</div>'+
    (k==='report'?dl('README.md','Download report'):'<a class="report-link" href="#report">Research findings</a>');
}
$('#skip').onclick=e=>{e.preventDefault();$('#page').focus();$('#page').scrollIntoView()};
const searchIndex=[
  ...Object.entries(sectionNames).map(([href,name])=>({href,name,label:'Section',words:''})),
  ...D.atlas.map((p,i)=>({href:'atlas/'+String(i+1).padStart(2,'0'),name:p.name,label:'Phenomenon '+(i+1),words:Object.values(p).join(' ')})),
  ...D.ideas.map(h=>({href:'ideas/'+h.id,name:h.name,label:h.id+' · Hypothesis',words:Object.values(h).join(' ')})),
  ...Object.entries(specs).map(([k,s])=>({href:'models/'+k,name:s[0],label:'Simulation',words:s.join(' ')})),
  ...['Thermal sleeve','Coil cancellation','Rinse tubing'].map((name,i)=>({href:'bench/e0'+(i+1),name,label:'Experiment',words:D.pages['e0'+(i+1)].replace(/<[^>]+>/g,' ')})),
  ...D.commercial.map((c,i)=>({href:'market/'+(i+1),name:c.name,label:'Commercial case',words:Object.values(c).join(' ')})),
  ...D.refs.map(x=>({url:x.url,name:x.reference,label:x.group+' · External source',words:x.url}))
];
const finder=$('#search'), searchBox=$('#global');
function matches(){
  const terms=searchBox.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const relevant=searchIndex.map(r=>{
    const name=(r.name+' '+r.label).toLowerCase(),body=r.words.toLowerCase();
    return {...r,score:terms.reduce((s,t)=>s+(name.includes(t)?4:body.includes(t)?1:-1000),0)};
  }).filter(r=>r.score>=terms.length).sort((a,b)=>b.score-a.score);
  $('#matches').innerHTML=relevant.map(r=>'<a '+(r.url?'target="_blank" rel="noopener noreferrer" href="'+esc(r.url)+'"':'href="#'+r.href+'"')+
    '><small>'+esc(r.label)+'</small>'+esc(r.name)+'</a>').join('')||'<p>No matching entries. Try a shorter search.</p>';
  $('#matches').scrollTop=0;
}
$('#find').onclick=()=>{closeMenus();searchBox.value='';matches();finder.showModal();searchBox.focus()};
searchBox.oninput=matches;
searchBox.onkeydown=e=>{
  if(e.key==='Enter')$('#matches a')?.click();
  if(e.key==='ArrowDown'){e.preventDefault();$('#matches a')?.focus()}
};
$('#matches').onclick=e=>{
  const a=e.target.closest('a');
  if(!a)return;
  finder.close();
  if(a.hash&&a.hash===location.hash&&!a.hasAttribute('target'))render()
};
finder.onclick=e=>{if(e.target===finder&&!(e.clientX>=finder.getBoundingClientRect().left&&e.clientX<=finder.getBoundingClientRect().right&&e.clientY>=finder.getBoundingClientRect().top&&e.clientY<=finder.getBoundingClientRect().bottom))finder.close()};
document.addEventListener('keydown',e=>{
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();if(!finder.open)$('#find').click()}
  if(e.key==='Escape'){
    if(finder.open){e.preventDefault();finder.close()}
    closeMenus()
  }
});

// Trace normalized Coulomb vectors in the plane of two point charges.
// Reflection supplies the other half of a symmetric field. Lines show direction,
// not calibrated flux density. No time evolution or current is implied.
function field(like){
  const span=122;
  const parts=['<svg viewBox="-340 -193 680 386" role="img" aria-label="'+
    (like?'Field lines diverge from two equal positive charges':'Field lines leave a positive charge and reach a negative charge')+'">'+
    '<defs><linearGradient id="wire" x1="-260" x2="260" y1="0" y2="0" gradientUnits="userSpaceOnUse">'+
    '<stop stop-color="#ffad63"/><stop offset=".28" stop-color="#ffce83"/><stop offset=".5" stop-color="'+(like?'#ffd896':'#d6fff0')+'"/><stop offset=".74" stop-color="'+(like?'#ffce83':'#7af5dc')+'"/><stop offset="1" stop-color="'+(like?'#ffad63':'#38d7d0')+'"/></linearGradient>'+
    '<radialGradient id="light"><stop stop-color="white" stop-opacity=".47"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>'+
    '<pattern id="dots" width="19" height="19" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".9" fill="#89c5cc" opacity=".33"/></pattern>'+
    '<rect id="pad" x="-340" y="-193" width="680" height="386"/></defs><use href="#pad" fill="url(#dots)"/>'];
  function vector(x,y){
    const a=x+span,b=x-span,p=1/Math.hypot(a,y)**3,q=(like?1:-1)/Math.hypot(b,y)**3;
    const u=a*p+b*q,v=y*(p+q),m=Math.hypot(u,v)||1;
    return [u/m,v/m];
  }
  const fixed=n=>n.toFixed(2);
  for(let i=0;i<40;i++){
    const angle=i*Math.PI/20;
    let x=-span+20*Math.cos(angle),y=20*Math.sin(angle),path='',arrow='';
    if(like&&i===0)continue;
    for(let j=0;j<280;j++){
      path+=(j?'L':'M')+fixed(x)+' '+fixed(y);
      const [vx,vy]=vector(x,y),[u,v]=vector(x+vx,y+vy);
      if(j===26&&i%2===0)arrow='translate('+fixed(x)+' '+fixed(y)+') rotate('+fixed(Math.atan2(v,u)*180/Math.PI)+')';
      if(x<-350||Math.abs(y)>200)break;
      x+=2*u;y+=2*v;
      if(x>=0&&!like){path+='L0 '+fixed(y);break}
    }
    for(const side of [1,-1]){
      parts.push('<g transform="scale('+side+' 1)"><path d="'+path+'" fill="none" stroke="url(#wire)" stroke-width="'+(i%2?'.85':'1.5')+'" opacity="'+(i%2?'.43':'.85')+'"'+(side<0&&!like?' style="stroke:#78f2da"':'')+'/>');
      if(arrow)parts.push('<path transform="'+arrow+' scale('+(side<0&&!like?-1:1)+' 1)" d="M5 0 -3.8 -3.3 -2 0 -3.8 3.3Z" fill="'+(side===1||like?'#ffcc80':'#84ffe3')+'"/>');
      parts.push('</g>');
    }
  }
  for(const x of [-span,span]){
    const pos=x<0||like,c=pos?'#ffba68':'#59ecd2';
    parts.push('<g transform="translate('+x+' 0)"><circle r="84" fill="'+c+'" opacity=".08"/><circle r="50" fill="url(#light)" opacity=".56"/>'+
      '<circle r="30" fill="'+c+'" opacity=".23"/><circle r="23" fill="'+c+'" stroke="#fff" stroke-opacity=".75" stroke-width="1.5"/>'+
      '<path stroke="#133444" stroke-width="3.4" stroke-linecap="round" d="M-8 0H8'+(pos?'M0 -8V8':'')+'"/></g>');
  }
  $('#electro').innerHTML=parts.join('')+'</svg>';
  $$('.modes button').forEach((el,i)=>el.setAttribute('aria-pressed',Boolean(i)===like));
  $('#field-note').textContent=like?'Two positive charges repel. The field cancels at the midpoint.':'Field lines point from positive to negative charge.';
}

function home(){
  $('#page').innerHTML=
   '<section class="intro"><div class="intro-copy">'+
   '<h1>Electricity beyond<br>AC and DC</h1>'+
   '<p>AC and DC describe how current changes over time. Explore what actually moves, where the energy comes from and which ideas are worth testing.</p>'+
   '<div class="start"><a class="explore" href="#atlas">'+ico('atlas')+'Explore 60 phenomena</a><a class="findings" href="#report">Read the findings</a></div></div>'+
   '<figure class="electro-figure"><div id="electro"></div>'+
   '<div class="modes" role="group" aria-label="Compare electric fields"><button data-like="0">Opposite charges</button><button data-like="1">Like charges</button></div>'+
   '<figcaption id="field-note" aria-live="polite"></figcaption></figure></section>'+
   '<div class="overview-grid">'+
   '<section class="leaderboard"><div class="bar title-line"><h2>Top-ranked phenomena</h2>'+
   '<select id="service" aria-label="Filter rankings by purpose"><option value="">All roles</option>'+
   [...new Set(D.ranking.phenomena.map(x=>x.role))].sort().map(t=>'<option>'+t+'</option>').join('')+'</select></div>'+
   '<p>Balanced score out of 100 across nine criteria, including evidence, safety and practical value.</p>'+
   '<div id="top-five" aria-live="polite"></div>'+
   '<div class="bar under"><a class="link" id="all-ranks" href="#rank">Compare all rankings</a><span>Higher scores indicate a better fit.</span></div></section>'+
   '<section id="plot" class="graphcard"></section></div>'+
   '<section class="bench-band"><div><h2>What would you test first?</h2>'+
   '<p>Our leading hypothesis is that insulation can help a thermoelectric generator on a surface that heats and cools. The model predicts a 25% gain at a 15-minute cycle and a 47% loss at one hour. Both predictions need a bench test.</p>'+
   '<div class="flex wrap"><a class="btn primary" href="#bench/e01">View the CAD $52 experiment</a><a href="#ideas" class="link">Read all 10 hypotheses</a></div></div>'+
   '<div class="study-links"><a href="#market">'+ico('market')+'Five commercial case studies</a><a href="#review">'+ico('review')+'Independent critical review</a>'+
   '<a href="#lean">'+ico('lean')+Object.values(D.proof.modules).reduce((n,m)=>n+m.theorems.length,0)+' Lean theorems</a><a href="#sources">'+ico('sources')+D.refs.length+' references and source code</a></div></section>';
  field(false);
  $$('.modes button').forEach(el=>el.onclick=()=>field(el.dataset.like==='1'));
  const service=$('#service');
  function leaders(){
    const rows=D.ranking.phenomena.filter(r=>!service.value||service.value===r.role).sort((a,b)=>b.balanced_score-a.balanced_score);
    $('#top-five').innerHTML=rows.slice(0,5).map(r=>
      '<a class="leader" href="#atlas/'+r.id+'"><span class="leader-no">'+(1+rows.filter(x=>x.balanced_score>r.balanced_score).length)+'</span>'+
      '<div><b>'+esc(r.name)+'</b><small>'+r.role+'</small></div>'+
      '<div class="meter"><i style="width:'+r.balanced_score+'%"></i></div><strong>'+r.balanced_score+'</strong></a>').join('');
    $('#all-ranks').href=service.value?'#rank/'+service.value:'#rank';
    $('#all-ranks').textContent=service.value?'Compare '+service.value.toLowerCase()+' rankings':'Compare all rankings';
  }
  service.onchange=leaders;leaders();
  chart('period',true);
}
