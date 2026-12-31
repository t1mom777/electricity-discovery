// Offline multicriteria ranking. Integer numerators ensure ties are exact.
const rankStates={};
function rankView(id){
 const cfg=D.ranking, metrics=cfg.criteria, profiles=cfg.profiles;
 const proposals=id==='hypotheses', kind=proposals?'hypotheses':'phenomena';
 const list=cfg[kind], roles=[...new Set(list.map(r=>r.role))].sort();
 const short=['Evidence','Bench','Cost','Safety','Market','Scale','Novelty','Value','Test'];
 const state=rankStates[kind]??={profile:0,w:profiles[0].weights.slice(),role:'',sort:'',term:'',open:''};
 if(roles.includes(id))Object.assign(state,{role:id,profile:0,w:profiles[0].weights.slice(),sort:'',term:'',open:''});
 const options=(arr)=>arr.map(([key,label])=>'<option value="'+key+'">'+esc(label)+'</option>').join('');
 const segmented=(label,a)=>'<div class="r-segment" role="group" aria-label="'+label+'">'+a.join('')+'</div>';
 const lists=segmented('Ranked list',['phenomena','hypotheses'].map((k,i)=>
    '<button data-go="rank'+(i?'/hypotheses':'')+'" aria-pressed="'+(k===kind)+'">'+(i?'10 hypotheses':'60 phenomena')+'</button>'));
 const presets=segmented('Weight profile',profiles.map((p,i)=>
    '<button data-profile="'+i+'">'+esc(p.label)+'</button>'));
 const slider=(c,i)=>'<label class="r-w"><span>'+esc(c.label)+' <output id="rw'+i+'"></output></span>'+
    '<input aria-label="'+esc(c.label)+' weight" type="range" min="0" max="50" step="1" data-w="'+i+'"></label>';
 const headings=metrics.map((m,i)=>'<th scope="col"><button data-sort="'+m.key+'" title="'+esc(m.question)+'" aria-label="Rank by '+esc(m.label)+'">'+short[i]+'</button></th>').join('');
 const filename=proposals?'hypothesis-rankings.csv':'rankings.csv';
 $('#page').innerHTML=head('Decision tool &nbsp; / &nbsp; Nine criteria','Rank the options',
    'Choose a goal, then compare entries that do the same job. Scores express engineering priorities. They do not measure efficiency or the chance of discovery.')+
    '<div class="bar r-list">'+lists+'<button class="link" id="r-jump">Show results</button><button class="link" id="r-help">How scoring works</button></div>'+
    '<section class="box r-pane"><div class="bar">'+presets+'<button class="link" id="r-reset">Reset all</button></div>'+
    '<p class="r-note" id="r-note"></p>'+
    '<details id="r-custom"><summary>Adjust weights <span id="r-total" class="mono"></span></summary>'+
    '<div class="r-weights">'+metrics.map(slider).join('')+'</div>'+
    '<p class="small">Weights are relative. Zero excludes a criterion. Choose a preset to restore its original values.</p></details>'+
    '<div class="r-tools"><label>Role<select id="r-role">'+options([['','All roles'],...roles.map(r=>[r,r])])+'</select></label>'+
    '<label>Rank by<select id="r-sort">'+options([['','Weighted score'],...metrics.map(m=>[m.key,m.label])])+'</select></label>'+
    '<label>Find an entry<input class="input" type="search" id="r-term" placeholder="Name, ID or keyword"></label>'+
    '<button class="btn" id="r-save">'+ico('down')+'Export view</button></div></section>'+
    '<div class="bar r-count"><span aria-live="polite" id="r-count"></span><div class="flex r-legend">Low '+[1,2,3,4,5].map(n=>grade(n)).join('')+' High</div></div>'+
    '<div class="box tablebox"><div class="scroll r-scroll" tabindex="0" aria-label="Ranking table"><table class="r-grid"><thead><tr>'+
    '<th scope="col">Rank</th><th scope="col">Entry · select for details</th><th scope="col"><button data-sort="">Score</button></th>'+
    headings+'</tr></thead><tbody id="r-body"></tbody></table></div></div>'+
    '<p class="small r-after">Choose a column to rank by it. A role changes the comparison group. Search keeps its ranks. Grades run from 1 to 5 with higher always preferable. Cost rewards affordability. Tied ranks skip the next place.</p>'+
    '<div class="flex wrap r-files">'+dl(filename,'All '+list.length+' ranks')+dl('assessments.csv','Grades & reasons')+
    dl('criteria.json','Criteria')+dl('rankings.py','Ranking code')+'</div>'+
    '<details id="r-guide" class="section"><summary>Scoring guide, energy budgets and sources</summary>'+prose('Ranking-guide')+'</details>';
 const role=$('#r-role'),sort=$('#r-sort'),term=$('#r-term'),body=$('#r-body');
 let visible=[];
 function grade(n,title=''){
    return '<span class="r-grade g'+n+'" title="'+esc(title)+'">'+n+'</span>';
 }
 function sync(){
    role.value=state.role;sort.value=state.sort;term.value=state.term;
    $$('[data-w]').forEach(x=>x.value=state.w[x.dataset.w]);draw();
 }
 function details(r){
    const record=proposals?D.ideas.find(h=>h.id===r.id):D.atlas[+r.id-1];
    const path=(proposals?'ideas/':'atlas/')+r.id;
    return '<tr class="r-detail"><td colspan="12"><div><p><strong>'+esc(r.name)+'</strong> · '+esc(r.reason)+'</p>'+
      '<p>'+esc(proposals?record.disprove:record.finding)+'</p>'+
      '<div class="r-marks">'+metrics.map((m,i)=>'<div>'+grade(r.grades[i])+'<span><b>'+esc(m.label)+'</b>'+esc(m.levels[r.grades[i]-1])+'</span></div>').join('')+'</div>'+
      '<p class="small">Across all '+list.length+' entries in this list, balanced rank is '+r.balanced_rank+
      '. Removing one criterion at a time gives '+(r.omit_one_best===r.omit_one_worst?'the same rank of '+r.omit_one_best+' in all nine trials.':'ranks from '+r.omit_one_best+' to '+r.omit_one_worst+'.')+'</p>'+
      '<div class="bar">'+btn(path,proposals?'Open proposal':'Open atlas entry','link')+ext(r.url,proposals?'Related study':'Evidence source')+'</div></div></td></tr>';
 }
 function row(r){
    const opened=r.id===state.open, key=metrics.findIndex(m=>m.key===state.sort);
    const subtitle=key<0?'':'<span class="r-mobile-grade"> · '+short[key]+' '+r.grades[key]+'/5</span>';
    return '<tr class="r-row" data-id="'+r.id+'"><td class="r-position">'+r.rank+'</td><td><button data-entry="'+r.id+'" aria-expanded="'+opened+'">'+
       esc(r.name)+' <span>'+(opened?'−':'+')+'</span></button><small>'+r.id+' · '+r.role+subtitle+'</small></td>'+
       '<td class="r-result"><b>'+r.value+'</b><div><i style="width:'+r.value+'%"></i></div></td>'+
       r.grades.map((g,i)=>'<td>'+grade(g,metrics[i].label+' · '+metrics[i].levels[g-1])+'</td>').join('')+'</tr>'+(opened?details(r):'');
 }
 function draw(keepPosition=false){
    if(!keepPosition)$('.r-scroll').scrollTop=0;
    const total=state.w.reduce((a,b)=>a+b,0),idx=metrics.findIndex(m=>m.key===state.sort);
    const profile=profiles[state.profile];
    const pool=list.filter(r=>!state.role||state.role===r.role);
    $('#r-total').textContent=(profile?'':'Custom · ')+'Σ '+total;
    $('#r-note').textContent=(profile?profile.note:'Custom priorities. Scores are normalized to a maximum of 100.')+
      (proposals?' All ten proposed improvements are untested on hardware.':'');
    if(idx>=0)$('#r-note').textContent=metrics[idx].question+' Equal grades share rank. The score column still reflects your weights.';
    $$('[data-w]').forEach((el,i)=>$('#rw'+i).textContent=state.w[i]);
    $$('[data-profile]').forEach(el=>el.setAttribute('aria-pressed',+el.dataset.profile===state.profile));
    $$('[data-sort]').forEach(el=>el.parentElement.setAttribute('aria-sort',el.dataset.sort===state.sort?'descending':'none'));
    if(!total){
       $('#r-count').textContent='Give at least one criterion a positive weight.';
       body.innerHTML='';$('#r-save').disabled=true;visible=[];return
    }
    let scored=pool.map(r=>{
       const n=r.grades.reduce((s,g,i)=>s+(g-1)*state.w[i],0);
       return {...r,n,order:idx===-1?n:r.grades[idx],value:+(25*n/total).toFixed(2)};
    }).sort((a,b)=>b.order-a.order||b.n-a.n||a.id.localeCompare(b.id));
    scored.forEach((r,i)=>r.rank=i&&scored[i-1].order===r.order?scored[i-1].rank:i+1);
    const q=state.term.toLowerCase().trim();
    visible=scored.filter(r=>[r.id,r.name,r.role,r.reason].join(' ').toLowerCase().includes(q));
    $('#r-save').disabled=!visible.length;
    $('#r-count').textContent=visible.length+' of '+pool.length+' · '+(state.role||'All roles')+' · '+(idx>=0?metrics[idx].label:(profile?.label||'Custom')+' score / 100');
    body.innerHTML=visible.map(row).join('')||'<tr><td colspan="12">No matches. Clear your search or choose another role.</td></tr>';
    if(idx>=0)$$('.r-row td:nth-child('+(idx+4)+')').forEach(td=>td.classList.add('r-selected'));
 }
 function preset(i){state.profile=i;state.w=profiles[i].weights.slice();sync()}
 $$('[data-profile]').forEach(el=>el.onclick=()=>preset(+el.dataset.profile));
 $$('[data-w]').forEach(el=>el.oninput=()=>{state.w[el.dataset.w]=+el.value;state.profile=-1;draw()});
 role.onchange=()=>{state.role=role.value;state.open='';draw()};
 sort.onchange=()=>{state.sort=sort.value;draw()};
 term.oninput=()=>{state.term=term.value;draw()};
 $$('[data-sort]').forEach(el=>el.onclick=()=>{sort.value=el.dataset.sort;sort.onchange()});
 $('#r-reset').onclick=()=>{Object.assign(state,{term:'',sort:'',role:'',open:''});preset(0);$('.r-scroll').scrollLeft=0};
 body.onclick=e=>{
    const button=e.target.closest('[data-entry]');if(!button)return;
    const code=button.dataset.entry;
    state.open=state.open===code?'':code;draw(true);
    const next=$('[data-entry="'+code+'"]');next.focus({preventScroll:true});
    if(state.open)next.scrollIntoView({block:'start',inline:'nearest'});
 };
 $('#r-help').onclick=()=>{$('#r-guide').open=true;$('#r-guide').scrollIntoView()};
 $('#r-jump').onclick=()=>$('.r-count').scrollIntoView();
 $('#r-save').onclick=()=>{
    const fields=metrics.map(m=>m.key);
    const rows=[['rank','id','name','role','role_filter','sort','profile','weighted_score',...fields,...fields.map(f=>f+'_weight'),'reason','source']];
    for(const r of visible)rows.push([r.rank,r.id,r.name,r.role,state.role||'all',state.sort||'weighted_score',profiles[state.profile]?.key||'custom',r.value,...r.grades,...state.w,r.reason,r.url]);
    save('ranked-'+kind+'.csv',rows.map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n'));
 };
 sync();
}
