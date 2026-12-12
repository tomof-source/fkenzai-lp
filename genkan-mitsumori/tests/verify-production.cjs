// 玄関見積ページの公開前の点検。いま公開中の版（origin/main）と見比べて、金額の計算が変わっていないかを確かめる。
// 2026-12-12 見直し：以前は 2026-10 の版（f77c20a）に固定して比べていたため、意図して直した申込欄まで「違う」と止まっていた。
//   比べる相手を「公開中の版」にし、止めるのは金額の計算と申込の送り先だけにした。申込欄とリンクの違いは一覧で知らせる（意図した直しか人が見る）。
// 使い方（リポジトリのルートで）
//   node genkan-mitsumori/tests/verify-production.cjs                 公開中の版と比べる（作業用の枝で使う）
//   node genkan-mitsumori/tests/verify-production.cjs --base <版>      比べる相手の版を指定する（例 --base HEAD~1）
//   node genkan-mitsumori/tests/verify-production.cjs <基準のHTML>     Gitの履歴が無いとき、基準のファイルを渡す
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path'),{execFileSync}=require('child_process');
const dir=path.resolve(__dirname,'..'), root=path.resolve(dir,'..'), rel='genkan-mitsumori/index.html';
const data=JSON.parse(fs.readFileSync(path.join(dir,'data.json')));
// Windows で取り出すと改行が CRLF になり、git show の中身（LF）と同じでも違って見えるため、改行をそろえてから比べる
const lf=s=>s.replace(/\r\n/g,'\n');
const candidate=lf(fs.readFileSync(path.join(dir,'index.html'),'utf8'));
const git=(...a)=>lf(execFileSync('git',a,{cwd:root,encoding:'utf8'}));

const args=process.argv.slice(2); let baseRev=null, baseFile=null;
for(let i=0;i<args.length;i++){ if(args[i]==='--base') baseRev=args[++i]; else baseFile=args[i]; }
let baseline, baseLabel;
if(baseFile){ baseline=lf(fs.readFileSync(baseFile,'utf8')); baseLabel=baseFile; }
else if(baseRev){ baseline=git('show',`${baseRev}:${rel}`); baseLabel=baseRev; }
else{
  baseline=git('show',`origin/main:${rel}`); baseLabel='origin/main（公開中の版）';
  // main で取り込んだ直後は公開中の版と同じ中身になり、比べても意味がない。そのときは1つ前に index.html を直した版と比べる
  if(baseline===candidate){
    const revs=git('log','-n','2','--format=%H','origin/main','--',rel).trim().split('\n');
    if(revs[1]){ baseline=git('show',`${revs[1]}:${rel}`); baseLabel=`${revs[1].slice(0,7)}（公開中の版の1つ前の直し）`; }
  }
}

// 止める点検1：申込の送り先が変わっていない
assert.equal((candidate.match(/var ENDPOINT = (.*?);/)||[])[1],(baseline.match(/var ENDPOINT = (.*?);/)||[])[1],'申込の送り先（ENDPOINT）が変わっています');
// 止める点検2：試作用の設定が混ざっていない
for(const marker of ['demo-banner','preview-data.js','fk_genkan_simple_preview','connect-src'])assert(!candidate.includes(marker),`試作用の設定が混ざっています: ${marker}`);
// 止める点検3：書いてある JavaScript がすべて読め、構造化データ（JSON-LD）は JSON として正しい
for(const m of candidate.matchAll(/<script([^>]*)>([\s\S]*?)<\/script>/g)){
  const type=(m[1].match(/type="([^"]*)"/)||[])[1]||'';
  if(/ld\+json/.test(type)){ JSON.parse(m[2]); continue; }
  if(type&&!/javascript|module/.test(type)) continue;
  new vm.Script(m[2]);
}

// 知らせるだけ：申込欄とリンクの違い（意図した直しかを人が見る）
function diffList(re){
  const a=baseline.match(re)||[], b=candidate.match(re)||[];
  const count=l=>l.reduce((m,x)=>(m.set(x,(m.get(x)||0)+1),m),new Map());
  const ca=count(a), cb=count(b), out={removed:[],added:[]};
  for(const [k,n] of ca) for(let i=0;i<n-(cb.get(k)||0);i++) out.removed.push(k);
  for(const [k,n] of cb) for(let i=0;i<n-(ca.get(k)||0);i++) out.added.push(k);
  out.orderChanged=!out.removed.length&&!out.added.length&&JSON.stringify(a)!==JSON.stringify(b);
  return out;
}
const formDiff=diffList(/<form\b[^>]*>|<input\b[^>]*>/g), linkDiff=diffList(/href="[^"]*"/g);

// 止める点検4：全部の組み合わせで、色・鍵ごとの金額が基準と同じ
function load(html){
 const s=html.match(/<script>([\s\S]*?)<\/script>/)[1];
 const core=s.slice(0,s.indexOf('function render(){'));
 const ctx={window:{},localStorage:{getItem(){return null},setItem(){}},document:{getElementById(){return {textContent:''}}}};vm.createContext(ctx);
 vm.runInContext(core+`;D=${JSON.stringify(data)}; globalThis.core={setProduct,normalize,st,designs,colorsWithPrice,listPrice,lockOptions,curHandle,total,glassAdd,choiceSnapshot,applyChoice};})();`,ctx);return ctx.core;
}
const old=load(baseline), next=load(candidate);let count=0;
for(const product of ['door','hikido','ydoor','yhk']){
 const grades=product==='door'?data.grades:data[product].grades;
 for(const grade of Object.keys(grades))for(const [design,item] of Object.entries(grades[grade]))for(const kind of Object.keys(item.kinds)){
  const output=[];
  for(const core of [old,next]){
   core.setProduct(product);Object.assign(core.st,{grade,design,base:kind.replace('ランマ付',''),ranma:kind.includes('ランマ付')});core.normalize();
   const result=[]; for(const color of core.colorsWithPrice(item,core.st.kind))for(const lock of core.lockOptions()){
    core.st.color=color.code;core.st.lock=lock.id;
    const handle=core.curHandle();result.push([core.st.design,core.st.kind,color.code,lock.id,core.total(core.listPrice(item,core.st.kind,color.cls),handle.h.add,false,lock.add,core.glassAdd(item,core.st.kind))]);
   }
   const snap=core.choiceSnapshot();core.applyChoice(snap);assert.deepStrictEqual(JSON.stringify(core.choiceSnapshot()),JSON.stringify(snap),`選択の控えを戻すと中身が変わります: ${product} ${grade} ${design} ${kind}`);
   output.push(JSON.stringify(result));
  }
  assert.equal(output[0],output[1],`金額が基準と違います: ${product} ${grade} ${design} ${kind}`);count++;
 }
}
const noteOf=d=>d.removed.length||d.added.length?{消えたもの:d.removed,増えたもの:d.added}:(d.orderChanged?'並び順だけ変わった':'変わりなし');
console.log(JSON.stringify({
  合格:true, 比べた相手:baseLabel, 金額を比べた組み合わせ:count,
  確かめたこと:['色・鍵ごとの金額がすべて同じ','選択の控えを戻しても中身が変わらない','申込の送り先が同じ','試作用の設定が無い','JavaScriptが読め、JSON-LDが正しい'],
  人が見ること:{申込欄:noteOf(formDiff), リンク:noteOf(linkDiff)},
  確かめていないこと:'画面の見え方・スマホの表示・操作・申込の送信は試していない。金額が価格表どおりかの照合でもない'
},null,2));
