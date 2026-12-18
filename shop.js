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
      h.textContent=mode==='roi' ? ({0:'Your Daily Operations',3:'Potential Savings',5:'Automation Costs'})[i] : (i===0?'Operations':'Output & frequency')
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
  const revenueLabel=mode==='down' ? numbers[3].parentElement.firstChild.textContent : ''
  function refresh(){
    if(mode==='down'){
      const label=form.metric.value==='Contribution at risk' ? 'Revenue minus variable costs per machine per hour ($)' : revenueLabel
      numbers[3].parentElement.firstChild.textContent=label
      ranges[3].setAttribute('aria-label',label+' slider')
    }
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
      show(usd(monthly)+' / month',Math.min(100,hours*count/7.44),(hours*count).toFixed(2)+' hours down per month. '+(hours*count>744?'Check for overlapping shutdowns. ':'')+'Based on '+form.metric.value.toLowerCase()+'.')
      report = [
        (form.metric.value==='Contribution at risk'?'Contribution at risk per shutdown':'Revenue affected per shutdown')+' '+usd(production),
        'Idle employee labor cost '+usd(labor)+' per shutdown',
        'Estimated monthly downtime impact '+usd(monthly),
        'Estimated annual downtime impact '+usd(monthly*12)
      ].join('\n')
    } else if (mode === 'roi') {
      const [minutes,times,people,wage,percent,setup,cost] = values
      const hours = minutes/60*times*people*52/12*percent/100
      const gross = hours*wage
      const net = gross-cost
      show(usd(net)+' / month',percent,percent+'% of task time saved. Monthly and annual benefits exclude the one-time setup cost.')
      report = [
        'Employee hours saved per month '+hours.toFixed(2)+' hours',
        'Value of time saved per month '+usd(gross),
        'Value of time saved per year '+usd(gross*12),
        'Estimated monthly benefit after costs '+usd(net),
        'Estimated annual benefit after costs '+usd(net*12),
        'Estimated first-year benefit after setup costs '+usd(net*12-setup),
        'Estimated time to recover your investment '+(setup===0?'No upfront cost':net>0?(setup/net).toFixed(2)+' months':'Not reached'),
        'First-year return on investment '+(setup+12*cost?((net*12-setup)*100/(setup+12*cost)).toFixed(1)+'%':'Not applicable with no costs')
      ].join('\n')
    } else {
      const done=inputs.filter(x=>x.checked).length
      show(done+' / '+inputs.length+' confirmed',100*done/inputs.length,'Assign an owner and review date for each open item.')
      report = inputs.filter(x=>!x.checked).map(x=>x.parentElement.innerText.trim()).join('\n') || 'All items checked. Schedule the next review and record who will own it.'
    }
    result.textContent = report

  }
  refresh()
  function summary() {
    const rows = [...form.querySelectorAll('input:not([type=range]),select')].map(x=>{
      let value=x.value
      if(x.type==='checkbox') value=x.checked?'Confirmed':'Review'
      if(mode==='roi' && x===numbers[4]) value+='%'
      return x.parentElement.firstChild.textContent.trim()+' ? '+value
    })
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
