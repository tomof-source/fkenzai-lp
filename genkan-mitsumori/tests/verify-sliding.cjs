// node genkan-mitsumori/tests/verify-sliding.cjs
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const data=require('../data.json');
const src=fs.readFileSync(__dirname+'/../index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const ctx={window:{},document:{getElementById:()=>({})},data};
vm.runInNewContext(src.slice(0,src.indexOf('function render(){'))+
  'D=data;globalThis.core={setProduct,st,normalize,slidingOptions,curHandle,applyChoice,choiceSnapshot,colorsWithPrice,lockOptions};})();',ctx);
const {setProduct,st,normalize,slidingOptions,curHandle,applyChoice,choiceSnapshot,colorsWithPrice,lockOptions}=ctx.core;
function check(product,values,expected){
  setProduct(product);Object.assign(st,values);normalize();
  assert.equal(curHandle().h.add,expected,JSON.stringify(values));
}
check('hikido',{handle:'pg0out',screen:'plain'},28900+57000);
check('hikido',{handle:'pg0both',screen:'rail'},49900);
check('hikido',{color:'AK',screen:'plain'},43900);
check('hikido',{grade:'sg',design:'S51',lock:'hk_touch',screen:'rail',handle:'sg1'},3000);
check('yhk',{base:'袖付',design:'Y01',screen:'fold'},49000);
check('yhk',{base:'4枚建',design:'A01',handle:'y1',screen:'rail',color:'LC'},32000+143000);
let count=0;
for(const product of ['hikido','yhk']){
 for(const [grade,group] of Object.entries(data[product].grades)){
  for(const [design,item] of Object.entries(group)) for(const kind of Object.keys(item.kinds)){
   setProduct(product);
   Object.assign(st,{grade,design,base:kind.replace('ランマ付',''),ranma:kind.includes('ランマ付')});
   normalize();
   for(const color of colorsWithPrice(item,kind)) for(const lock of lockOptions()){
    Object.assign(st,{color:color.code,lock:lock.id});
    for(const handle of slidingOptions().handles){
     st.handle=handle.id;
     const {screens}=slidingOptions();
     if((handle.inside && st.base!=='袖付')||(grade==='sg' && lock.id!=='manual')) assert.equal(screens.length,1);
     for(const screen of screens){
      st.screen=screen.id;
      const snap=choiceSnapshot();
      setProduct(product);applyChoice(snap);normalize();
      assert.equal(curHandle().h.add,handle.add+screen.add);
      assert.equal(slidingOptions().screen.id,screen.id);
      assert.equal(slidingOptions().handle.id,handle.id);
      count++;
     }
    }
   }
  }
 }
}
console.log('引戸の選択・復元・差額',count,'件 OK');
