import assert from 'node:assert/strict'
import {stackRequest,unsubscribe} from './stack-request.mjs'
const sent=new Map()
const fake={allow:async()=>true,requestOnce:async x=>sent.set(x.email+x.day,x),suppressVerifiedToken:async x=>x==='a'.repeat(44)}
const test=async(data,gateway)=> (await stackRequest(new Request('https://www.bluehippocyber.com/api/stack',{method:'POST',headers:{Origin:'https://www.bluehippocyber.com','Content-Type':'application/json'},body:JSON.stringify(data)}),gateway)).status
const data={email:'sample@example.invalid',marketing:false}
assert.equal(await test(data),503)
assert.equal(await test({...data,website:'bot'},fake),400)
assert.equal(await test({...data,email:'wrong'},fake),400)
assert.equal(await test(data,{allow:async()=>false}),429)
for(let i=0;i<2;i++)assert.equal(await test(data,fake),202)
assert.equal(sent.size,1)
assert.equal([...sent.values()][0].marketingRequested,false)
assert.equal(await unsubscribe('bad',fake),400)
assert.equal(await unsubscribe('a'.repeat(44),fake),204)
console.log('Mock provider tests passed')
