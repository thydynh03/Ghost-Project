"""Rebuild the offline editor after changing the vocabulary."""
from plan import *
data=json.dumps([choices,faces,read(HERE/'demo.json')],ensure_ascii=False).replace('</','<\\/')
page="""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thị trấn luật lệ · Bàn phân cảnh</title>
<style>body{background:#0e1826;color:#fff5df;font:16px/1.5 system-ui;max-width:1050px;margin:auto;padding:24px}small,b{color:#ffc875}article{background:#172639;border:1px solid #30435d;border-radius:12px;margin:20px 0;padding:18px}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px}button,input,select{font:inherit;border-radius:6px;padding:8px;border:1px solid #496582;background:#0d1928;color:white;box-sizing:border-box}select,input{display:block;width:100%}button{cursor:pointer;margin-right:6px}button:hover,#save{background:#ffcb79;color:#122336}p{color:#bdd3e5}header{display:flex;align-items:center;flex-wrap:wrap;gap:8px}strong{margin-right:auto}#bar{position:sticky;top:0;background:#0e1826;padding:12px 0}#open{max-width:260px}</style>
<small>THỊ TRẤN LUẬT LỆ / STUDIO</small><h1>Bàn phân cảnh</h1><p>Chọn động tác theo ý định và giữ nét mặt tới khi có thông tin mới. Mỗi thẻ tạo một cú máy. Tải JSON về rồi chạy bằng Blender qua run.py.</p>
<header id="bar"><strong id="total"></strong><button id="new">+ Cảnh</button><button id="save">Tải JSON</button><input type="file" id="open" accept=".json" aria-label="Mở JSON"></header><main></main>
<script>
const [options,faces,sample]=DATA;
let rows=structuredClone(sample);
const el=(tag,parent,txt='')=>{const x=document.createElement(tag);x.textContent=txt;parent.append(x);return x};
const names={actor:'Vai chính',action:'Động tác',face:'Nét mặt',camera:'Góc máy',bg:'Bối cảnh',prop:'Đạo cụ',npc:'Vai phụ',fx:'Hiệu ứng'};
function update(){
const frames=rows.reduce((s,r)=>s+Math.round(r.seconds*60),0);
document.querySelector('#total').textContent=rows.length+' cảnh · '+(frames/60).toFixed(2)+' giây · '+frames+' hình ở 60 fps'}
function draw(){
const main=document.querySelector('main');main.replaceChildren();update();
rows.forEach((r,i)=>{
const card=el('article',main),head=el('header',card);
el('strong',head,'Cảnh '+(i+1));
for(const [label,fn] of [['↑',()=>i&&rows.splice(i-1,0,...rows.splice(i,1))],['↓',()=>i+1<rows.length&&rows.splice(i+1,0,...rows.splice(i,1))],['Nhân đôi',()=>rows.splice(i+1,0,{...r})],['Bỏ',()=>rows.length>1&&rows.splice(i,1)]])el('button',head,label).onclick=()=>{fn();draw()};
const fields=el('section',card);
function field(k,l,parent){
const input=el('input',el('label',parent,l));input.value=r[k];
if(k==='seconds'){input.type='number';input.min=.2;input.step=.1}
input.oninput=()=>{r[k]=k==='seconds'?Number(input.value):input.value;update()}}
field('name','Tên cảnh',fields);field('seconds','Số giây',fields);
const note=el('p',card);
function explain(){const f=faces[r.face];note.textContent=f.trigger+' '+f.acting+' · '+f.status}
for(const [k,l] of Object.entries(names)){
const x=el('select',el('label',fields,l));
for(const v of options[k])el('option',x,k==='face'?v+' · '+faces[v].title:v).value=v;
x.value=r[k];x.onchange=()=>{r[k]=k==='face'?Number(x.value):x.value;explain()}}
explain();field('line','Lời thoại hoặc lời kể cho phụ đề',card);
})}
document.querySelector('#new').onclick=()=>{rows.push({...sample[0],name:'Cảnh mới',line:''});draw();window.scrollTo(0,document.body.scrollHeight)};
const valid=data=>Array.isArray(data)&&data.length&&data.every(r=>r&&typeof r.name==='string'&&typeof r.line==='string'&&Number.isFinite(r.seconds)&&r.seconds>=.2&&Object.keys(options).every(k=>options[k].includes(r[k])));
document.querySelector('#save').onclick=()=>{if(!valid(rows))return alert('Mỗi cảnh cần ít nhất 0,2 giây');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(rows,null,2)],{type:'application/json'}));a.download='shots.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)};
document.querySelector('#open').onchange=async e=>{try{const data=JSON.parse((await e.target.files[0].text()));if(!valid(data))throw Error();rows=data;draw()}catch{alert('Cần tệp shot list giống demo.json. Bản đang chỉnh được giữ lại.')}};
draw()</script></html>"""
(HERE/'editor.html').write_text(page.replace('=DATA;', '='+data+';'),encoding='utf8')
