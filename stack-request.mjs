// Provider contract. Keep unbound until the CRM and sender pass an end-to-end test.
// gateway.requestOnce must atomically dedupe, record consent and enqueue transactional delivery.
// Marketing requires confirmed opt-in. Signed unsubscribe links must suppress future marketing.
export async function stackRequest(request,gateway) {
 const reply=status=>new Response(null,{status,headers:{'Cache-Control':'no-store'}})
 if(!gateway)return reply(503)
 if(request.method!=='POST'||request.headers.get('Origin')!=='https://www.bluehippocyber.com')return reply(403)
 if(!/^application\/json(\s*;|$)/i.test(request.headers.get('Content-Type')||''))return reply(415)
 if(Number(request.headers.get('Content-Length'))>2048)return reply(413)
 try{
  const raw=await request.text()
  if(raw.length>2048)return reply(413)
  let data
  try{data=JSON.parse(raw)}catch{return reply(400)}
  if(!data||typeof data!=='object'||data.website||typeof data.marketing!=='boolean'||typeof data.email!=='string')return reply(400)
  const email=data.email.trim().toLowerCase()
  if(email.length>254||!/^([a-z0-9_+.-]{1,64})@([a-z0-9-]+\.)+[a-z]{2,63}$/.test(email)||email.includes('..'))return reply(400)
  if(!await gateway.allow(request.headers.get('CF-Connecting-IP'),email))return reply(429)
  const stamp=new Date().toISOString()
  await gateway.requestOnce({email,stamp,resource:'technology-stack-v1',day:stamp.slice(0,10),marketingRequested:data.marketing,notice:'stack-v1',source:'/resources/technology-stack'})
  return reply(202)
 }catch{return reply(503)}
}
export async function unsubscribe(token,gateway){
 if(!gateway)return 503
 if(!/^[A-Za-z0-9_-]{32,200}$/.test(token))return 400
 try{return await gateway.suppressVerifiedToken(token)?204:400}catch{return 503}
}
