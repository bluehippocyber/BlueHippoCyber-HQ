const form = document.querySelector('#worksheet')
if (form) {
  const result = document.querySelector('#result')
  const download = document.querySelector('#download')
  const dollars = new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'})
  const usd = n => dollars.format(n)
  const mode = form.dataset.mode
  const headline=document.querySelector('#headline'), bar=document.querySelector('progress'), legend=document.querySelector('#legend')
  const copy=document.querySelector('#copy'), printButton=document.querySelector('#print')
  const numbers=[...form.querySelectorAll('[type=number]')]
  const ranges=numbers.map((field,i)=>{
    const label=field.parentElement
    if(i===0 || i===3 || (mode==='roi' && i===5)){
      const h=document.createElement('h2')
      h.textContent=i===0?'Operations':i===3?(mode==='roi'?'Capacity':'Output & frequency'):'Investment'
      label.before(h)
    }
    const r=document.createElement('input')
    r.type='range'
    r.min=field.min
    r.step=field.step==='1'?1:0.01
    r.setAttribute('aria-label',label.textContent.trim()+' slider')
    r.oninput=()=>{field.value=r.value}
    label.after(r)
    const group=document.createElement('div')
    label.before(group)
    group.append(label,r)
    return r
  })
  function show(title,share,note){
    headline.textContent=title
    bar.value=share
    legend.textContent=note
  }
  function refresh(){
    copy.textContent='Copy results'
    ranges.forEach((r,i)=>{
      const x=numbers[i]
      r.max=Math.min(+x.max,Math.max(100,+x.defaultValue*4,+x.value||0))
      r.value=x.value
    })
    const invalid=!form.checkValidity()
    download.hidden=copy.disabled=printButton.disabled=invalid
    if(invalid){
      show('Check highlighted fields',0,'Use a value within the displayed range.')
      result.textContent=numbers.filter(x=>!x.validity.valid).map(x=>x.parentNode.innerText+' ('+x.min+' to '+x.max+(x.step==='1'?', whole numbers':'')+')').join('\n')
      return
    }
    calculate()
  }
  form.oninput=refresh
  document.querySelector('#reset').onclick=()=>{form.reset();refresh()}
  printButton.onclick=()=>window.print()
  copy.onclick=async()=>{
    try{await navigator.clipboard.writeText(summary());copy.textContent='Copied'}
    catch{copy.textContent='Use Download report'}
  }
  form.onsubmit = event => {
    event.preventDefault()
    refresh();result.focus()
  }
  function calculate(){
    const inputs = [...form.querySelectorAll('input:not([type=range])')]
    const values = inputs.map(x => x.valueAsNumber)
    let report
    if (mode === 'down') {
      const [stations,staff,wage,rate,hours,count] = values
      const production = stations*rate*hours
      const labor = staff*wage*hours
      const monthly = (form.metric.value === 'Idle labor' ? labor : production)*count
      show(usd(monthly)+' / month',Math.min(100,hours*count/7.44),'Stopped time '+(hours*count).toFixed(2)+' h against a 744-hour month. '+(hours*count>744?'Check for overlapping events. ':'')+'Estimate only. Verify missed orders before reporting realized loss or profit.')
      report = 'Per incident · '+form.metric.value+'\n'+(form.metric.selectedIndex===1?'Contribution exposure (enter contribution per station-hour) ':'Potential billings affected ')+''+usd(production)+'\nIdle labor '+usd(labor)+'\nMonthly impact '+usd(monthly)+'\nAnnual impact '+usd(monthly*12)+'\nMonthly and annual totals use only the selected measure. Delayed work may be recovered.'
    } else if (mode === 'roi') {
      const [minutes,times,people,wage,percent,setup,cost] = values
      const hours = minutes/60*times*people*52/12*percent/100
      const gross = hours*wage
      const net = gross-cost
      show(usd(net)+' / month',percent,percent+'% of task time recovered. '+(net>0?'Pilot one workflow and measure exceptions.':'Review recurring costs before investing.'))
      report = 'Year one ROI '+(setup+12*cost?((net*12-setup)*100/(setup+12*cost)).toFixed(1)+'% of total year-one spend':'undefined without costs')+'\n'+form.task.value+'\nHours recovered per month '+hours.toFixed(2)+'\nMonthly capacity value '+usd(gross)+'\nAnnual capacity value '+usd(gross*12)+'\nNet per month '+usd(net)+'\nAnnual net '+usd(net*12)+'\nYear one after setup '+usd(net*12-setup)+'\nCapacity payback '+(setup===0?'No upfront cost':net>0?(setup/net).toFixed(2)+' months':'Not reached')+'\nCapacity is not guaranteed cash savings.'
    } else {
      const done=inputs.filter(x=>x.checked).length
      show(done+' / '+inputs.length+' confirmed',100*done/inputs.length,'Assign an owner and review date for each open item.')
      report = inputs.filter(x=>!x.checked).map(x=>x.parentElement.innerText.trim()).join('\n') || 'All items checked. Schedule the next review and record who will own it.'
    }
    result.textContent = report

  }
  refresh()
  function summary() {
    const rows = [...form.querySelectorAll('input:not([type=range]),select')].map(x=>x.parentElement.firstChild.textContent.trim()+' — '+(x.type==='checkbox'?(x.checked?'Confirmed':'Review'):x.value))
    return [document.title,location.href,new Date().toISOString(),...rows,headline.textContent,legend.textContent,result.textContent,document.querySelector('#limits').innerText].join('\n')
  }
  download.onclick=()=>{
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([summary()],{type:'text/plain'}))
    a.download = location.pathname.split('/').pop()+'.txt'
    a.click()
    setTimeout(()=>URL.revokeObjectURL(a.href),2000)
  }
}
for(const f of document.querySelectorAll('.request')){
  f.onsubmit = e=>{
    e.preventDefault()
    if(f.companyUrl.value || !f.note.value.trim()) return
    location.href='mailto:bluehippo.cyber@gmail.com?subject=Discovery%20call&body='+encodeURIComponent(f.note.value.trim()+'\nPreferred time and zone: '+f.when.value.trim())
  }
}
document.querySelectorAll('.request button').forEach(b=>b.disabled=false)
