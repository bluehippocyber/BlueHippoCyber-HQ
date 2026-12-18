from build import *
guides={
'technology-stack':('The BlueHippoCyber Industrial Technology Stack','Map each operational risk to an owner before choosing software.',[
'Managed IT | Proposed NinjaOne for office inventory, RMM, PSA, remote support, patching, documentation and backups. Reconcile one test ticket with the asset and restore record.',
'OT visibility | Proposed Dragos for industrial assets, threat detection, intelligence, vulnerability context and managed monitoring. Have engineering validate passive observations against drawings.',
'Network boundaries | Proposed FortiGate and FortiManager for segmentation, an industrial DMZ and approved remote access. Document each flow and its rollback owner.',
'Identity and detection | Proposed Microsoft Entra ID with MFA, Defender for Business on eligible endpoints and Sentinel for incident correlation. Estimate log volume first.',
'Automation | Python and Codex support our internal work. Evaluate n8n, Claude and Promptfoo with synthetic orders, scoped access and human approval before client use.',
'Operations | BHC uses Cloudflare, Notion and GitHub internally. Confirm client isolation, export rights, retention and support costs in writing before onboarding.']),
'industrial-security':('Industrial Cybersecurity Checklist','Use the SANS five ICS controls to structure a shift review.',[
'Incident response | Rehearse loss of operator visibility on paper. Name the person authorized to call a safe stop and record the escalation chain.',
'Defensible architecture | Mark business, DMZ and control zones on an approved drawing. Give each permitted crossing a purpose and owner.',
'Visibility | Compare approved passive inventories with engineering records. Investigate unknown assets through the process owner.',
'Remote access | Review named vendor accounts, MFA, session records and expiry. Require approval for each maintenance window.',
'Risk-based remediation | Rank exposure by consequence and reachability. Verify OEM support, isolated testing and rollback before scheduling changes.']),
'manufacturing-it':('Manufacturing IT Readiness Checklist','Trace one approved work order from release to shipment.',[
'Release | Match the drawing revision on a sample job to its signed release. Identify who can revoke an obsolete packet.',
'Workstations | Record support dates and software licenses for scheduling, CAD and shipping PCs. Separate machine-connected systems.',
'Dependencies | Map the file share, identity service and printer used on each shift. Record the fallback if one is unavailable.',
'Recovery | Ask for dated evidence that a sample job packet can be recovered in isolation. Check drawings, attachments and permissions.',
'Handoff | Ask the next shift to locate emergency contacts and the approved offline procedure without using the primary file share.']),
'warehouse':('Distribution and Warehouse Technology Checklist','Follow one shipment through receiving, picking and dispatch.',[
'Receiving | Identify where incoming labels are matched to the purchase order and how duplicates are flagged.',
'Coverage | Mark scanner disconnects by aisle and shift using existing logs. Separate device faults from network issues.',
'Picking | Confirm spare batteries, approved devices and a named owner for replenishment.',
'Dispatch | Verify the alternate printer, carrier cutoff and escalation contact against the shipping desk procedure.',
'Reconciliation | Walk through one offline pick on paper. Identify who reconciles it with the WMS and prevents duplicate shipment.']),
'downtime-prevention':('Production Downtime Prevention Guide','Turn the last stoppage into a prevention plan.',[
'Measure | Record the first missed cycle, restart and first good part. Subtract scheduled breaks and overlapping outages.',
'Locate | Ask the shift lead which dependency failed first. Separate machine, power, network and file availability.',
'Estimate | Two stations at $150 per hour for three hours expose $900 of billings. Reconcile later shipments before declaring loss.',
'Prioritize | Compare frequency, safety impact and recovery time. Assign one prevention task with a due date.',
'Verify | Review the next four shifts for recurrence and compare recovery time with the baseline.']),
'ai-security':('AI Security Readiness Checklist','Test an order assistant with fictional customer data.',[
'Boundary | List permitted fields. Exclude credentials, controlled drawings and personal data from the trial.',
'Permissions | Use read-only sample records. Confirm the assistant cannot release jobs or change payment details.',
'Accuracy | Seed ten orders with missing quantities and mismatched units. Require uncertainty to be flagged for review.',
'Approval | Name the reviewer who compares the proposed entry with its source before any write.',
'Fallback | Disable the trial in a sandbox and demonstrate manual processing. Record retention and deletion responsibilities.']),
'industrial-recovery':('Industrial Backup and Recovery Checklist','Review recovery evidence with engineering and the equipment vendor.',[
'PLC | Locate the approved project, firmware version, hardware configuration and version-compatible engineering tools.',
'HMI | Match runtime files to editable source, tag maps, recipes and alarm settings. Confirm license recovery steps.',
'Applications | Document database consistency, dependencies, certificates and restore order for SCADA, historians and production scheduling.',
'Copies | Identify an independent protected copy and its custodian. Compare the last verified copy with the acceptable data loss window.',
'Acceptance | Review an isolated OEM-approved recovery exercise. Record elapsed time and engineering sign-off. Never use operating machinery for a restore test.'])}
safe='Safety and continuity come first. Keep RMM, automated patching and active scans off production controls. Coordinate with engineering and the equipment vendor.'
offer=link('/pricing','Explore the $249 health check','p')
page('/pricing','Business IT and security health check · $249','Start with one business IT environment. Agree on covered devices and access in writing before work begins.',plate('health-check','<h3>$249 · IT and security health check</h3><p>Review computer and network health, backup readiness, basic cybersecurity and potential downtime risks. Get prioritized recommendations and a 30-minute results consultation. Excludes remediation, intrusive production OT testing and compliance certification.</p>'+book)+'<p>Other starting options</p>'+link('/tools/shop-technology-checklist','Free readiness assessment')+'<p>$99 remote IT troubleshooting for one issue, up to 60 minutes. Parts and licenses excluded.</p><p>Workflow automation setup from $499 for one agreed workflow. Managed IT from $500/month for named systems and agreed support hours. Licensing, extra work and emergency coverage require separate written scope.</p>')
groups=['Free calculators','Free assessments','Our technology stack','Downloadable guides','Industrial cybersecurity checklists','Research and technical labs']
cards=[[] for g in groups]
def card(i,path):
 t,d,b=pages[path]
 cards[i].append(f'<a class="resource" href="{path}"><b aria-hidden="true">{["∑","☑","◇","↓","✓","⌘"][i]}</b> {esc(t)}<p>{esc(d)}</p>Open →</a>')
for slug,(_,_,m,*_) in tools.items():
 path='/tools/'+slug
 t,d,b=pages[path]
 page(path,t,d,b+(link('/pricing','Explore automation from $499') if m=='roi' else offer))
 card(int(m in ['cad','shop']),path)
for k,(t,d,items) in guides.items():
 path='/resources/'+k
 body=''.join('<h2>'+a+'</h2><p>'+b+'</p>' for a,b in [x.split(' | ') for x in items])
 if k=='technology-stack':
  body='<p>v1.0 · For manufacturing, distribution, welding, fabrication, machine shops, water utilities and industrial contractors. Proposed products require client-specific evaluation. No lab qualification or vendor partnership is implied.</p>'+body+'<form id="stack"><fieldset disabled><legend>Get the Industrial Technology Stack</legend><label>Work email<input class="in" name="email" type="email" maxlength="254" required></label><input name="website" hidden><label><input type="checkbox" name="marketing"> Optional industrial technology updates. Unsubscribe anytime.</label><button class="btn btn-p">Email Me the Stack</button></fieldset><p role="status">Email delivery is currently unavailable. The overview above is free.</p></form>'
 else:body+=link('/guides/'+k+'.pdf','Download PDF','p')
 page(path,t,d,body+'<p>'+safe+'</p>'+offer)
 card(2 if k=='technology-stack' else 4 if k in ['industrial-security','industrial-recovery'] else 3,path)
page('/resources/recovery-lab','Tabletop lab · lost job files','Practice a recovery decision with a fictional machine shop.','<h2>Scenario</h2><p>At 06:15 a shared folder disappears. The last approved revision was released at 05:45. The backup is from 04:00. Give the team ten minutes to identify the missing release and escalation owner.</p><h2>Pass criteria</h2><p>Record the 135-minute recovery gap, prevent use of an outdated drawing and identify who verifies the recovered packet before release. Use paper only.</p>'+link('https://csrc.nist.gov/pubs/sp/800/82/r3/final','NIST SP 800-82 Rev. 3')+link('/projects','Technical projects'))
card(5,'/resources/recovery-lab')
page('/resources','Industrial resource library','Choose a worksheet, field guide or technical exercise.',''.join('<h2>'+g+'</h2><div class="fields">'+''.join(c)+'</div>' for g,c in zip(groups,cards))+offer)
for k in ['privacy','terms']:
 s=(out/(k+'.html')).read_text(encoding='utf8')
 put(k+'.html',s.replace('</head>',f'<link rel="canonical" href="{root}/{k}"><meta name="description" content="BlueHippoCyber {k} information for website visitors and service inquiries."></head>'))
put('theme.css',(out/'theme.css').read_text(encoding='utf8')+Path('resources.css').read_text(encoding='utf-8-sig'))

