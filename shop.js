const form = document.querySelector('#worksheet')
if (form) {
  const result = document.querySelector('#result')
  const download = document.querySelector('#download')
  const dollars = new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'})
  const usd = n => dollars.format(n)
  const mode = form.dataset.mode
  form.oninput = () => {result.textContent = ''; download.hidden = true}
  form.onsubmit = event => {
    event.preventDefault()
    const inputs = [...form.querySelectorAll('input')]
    const values = inputs.map(x => x.valueAsNumber)
    let report
    if (mode === 'down') {
      const [stations,staff,wage,rate,hours,count] = values
      const production = stations*rate*hours
      const labor = staff*wage*hours
      const monthly = (form.metric.value === 'Idle labor' ? labor : production)*count
      report = 'Per incident · '+form.metric.value+'\nProduction exposure '+usd(production)+'\nIdle labor '+usd(labor)+'\nMonthly impact '+usd(monthly)+'\nAnnual impact '+usd(monthly*12)+'\nMonthly and annual totals use only the selected measure. Delayed work may be recovered.'
    } else if (mode === 'roi') {
      const [minutes,times,people,wage,percent,setup,cost] = values
      const hours = minutes/60*times*people*52/12*percent/100
      const gross = hours*wage
      const net = gross-cost
      report = form.task.value+'\nHours recovered per month '+hours.toFixed(2)+'\nMonthly capacity value '+usd(gross)+'\nAnnual capacity value '+usd(gross*12)+'\nNet per month '+usd(net)+'\nAnnual net '+usd(net*12)+'\nYear one after setup '+usd(net*12-setup)+'\nCapacity payback '+(setup===0?'No upfront cost':net>0?(setup/net).toFixed(2)+' months':'Not reached')+'\nCapacity is not guaranteed cash savings.'
    } else {
      report = inputs.filter(x=>!x.checked).map(x=>x.parentElement.innerText.trim()).join('\n') || 'All items checked. Schedule the next review and record who will own it.'
    }
    result.textContent = report
    download.hidden = false
    result.focus()
  }
  download.onclick = () => {
    const rows = [...form.querySelectorAll('input,select')].map(x=>x.parentElement.firstChild.textContent.trim()+' — '+(x.type==='checkbox'?(x.checked?'Confirmed':'Review'):x.value))
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([[document.title,new Date().toISOString(),...rows,result.textContent,document.querySelector('#limits').innerText].join('\n')],{type:'text/plain'}))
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
