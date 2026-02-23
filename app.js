var C=3,R=3,H=[],D=[],A=[];
function init(r,c,h,d,a){R=r;C=c;H=h||mk(c,function(i){return"Header "+(i+1)});D=d||mk(r,function(){return mk(c,function(){return""})});A=a||mk(c,function(){return"left"});draw()}
function mk(n,fn){var a=[];for(var i=0;i<n;i++)a.push(fn(i));return a}
function draw(){rTbl();uMD()}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}
function rTbl(){
var t=document.getElementById("tbl"),s="<thead><tr>";
for(var j=0;j<C;j++){
s+='<th><div style="display:flex;flex-direction:column;align-items:stretch">';
s+='<input class="ci" value="'+esc(H[j])+'" oninput="H['+j+']=this.value;uMD()" placeholder="Header">';
s+='<div class="as">';
var als=["left","center","right"];
for(var k=0;k<3;k++){
var al=als[k],sym=al==="left"?"L":al==="center"?"C":"R";
var cls=A[j]===al?" on":"";
s+='<button class="ab'+cls+'" onclick="A['+j+']='+"'"+al+"'"+';draw()">'+sym+"</button>";
}
s+="</div></div></th>";
}
s+='<th class="ra"></th></tr></thead><tbody>';
for(var i=0;i<R;i++){
s+="<tr>";
for(var j=0;j<C;j++){
var st=A[j]==="center"?"text-align:center":A[j]==="right"?"text-align:right":"";
s+='<td><input class="ci" style="'+st+'" value="'+esc(D[i][j])+'" oninput="D['+i+']['+j+']=this.value;uMD()" placeholder="..."></td>';
}
s+='<td class="ra"><button class="rx" onclick="rmR('+i+')" title="Delete row">&times;</button></td>';
s+="</tr>";
}
s+="</tbody>";
t.innerHTML=s;
}
function uMD(){
var w=mk(C,function(j){var m=H[j].length;for(var i=0;i<R;i++)m=Math.max(m,D[i][j].length);return Math.max(m,3)});
var lines=[];
var hdr="|";for(var j=0;j<C;j++)hdr+=" "+pad(H[j],w[j])+" |";lines.push(hdr);
var sep="|";for(var j=0;j<C;j++){
var al=A[j],d="-".repeat(w[j]);
if(al==="center")sep+=" :"+d.slice(0,-2)+": |";
else if(al==="right")sep+=" "+d.slice(0,-1)+": |";
else sep+=" "+d+" |";
}lines.push(sep);
for(var i=0;i<R;i++){var row="|";for(var j=0;j<C;j++)row+=" "+pad(D[i][j],w[j],A[j])+" |";lines.push(row)}
var md=lines.join("\n");
var el=document.getElementById("mdO");
var colored=md.replace(/\|/g,'<span style="color:#7b2ff7">|</span>').replace(/([-:]+)/g,'<span style="color:#444">$1</span>');
el.innerHTML=colored;
el.dataset.raw=md;
renderPrev(md);
}
function pad(s,w,al){
var d=w-s.length;if(d<=0)return s;
if(al==="center"){var l=Math.floor(d/2),r=d-l;return " ".repeat(l)+s+" ".repeat(r)}
if(al==="right")return " ".repeat(d)+s;
return s+" ".repeat(d);
}
function renderPrev(md){
var lines=md.split("\n");if(lines.length<3)return;
var hs=lines[0].split("|").filter(function(x){return x.trim()!=""}).map(function(x){return x.trim()});
var s='<table><thead><tr>';
for(var j=0;j<hs.length;j++){var al=A[j]||"left";s+='<th style="text-align:'+al+'">'+esc(hs[j])+"</th>"}
s+="</tr></thead><tbody>";
for(var i=2;i<lines.length;i++){
var cells=lines[i].split("|").filter(function(x){return x.trim()!=""}).map(function(x){return x.trim()});
s+="<tr>";for(var j=0;j<cells.length;j++){var al=A[j]||"left";s+='<td style="text-align:'+al+'">'+esc(cells[j])+"</td>"}s+="</tr>";
}
s+="</tbody></table>";
document.getElementById("prev").innerHTML=s;
}
function addR(){D.push(mk(C,function(){return""}));R++;draw()}
function addC(){C++;H.push("Header "+C);for(var i=0;i<R;i++)D[i].push("");A.push("left");draw()}
function delR(){if(R>1){D.pop();R--;draw()}}
function delC(){if(C>1){C--;H.pop();A.pop();for(var i=0;i<R;i++)D[i].pop();draw()}}
function rmR(i){if(R>1){D.splice(i,1);R--;draw()}}
function reset(){init(3,3)}
function cpMD(){
var md=document.getElementById("mdO").dataset.raw;
navigator.clipboard.writeText(md).then(function(){
var b=document.getElementById("cpB");b.classList.add("ok");b.textContent="\u2705 Copied!";
setTimeout(function(){b.classList.remove("ok");b.innerHTML="&#x1F4CB; Copy"},1500);
});
}
function impCSV(){
var txt=document.getElementById("csvT").value.trim();
if(!txt)return;
var sep=document.getElementById("sep").value;
var rows=txt.split("\n").map(function(r){return r.split(sep)});
if(rows.length<1)return;
var nc=Math.max.apply(null,rows.map(function(r){return r.length}));
var h=rows[0].map(function(c){return c.trim()});
while(h.length<nc)h.push("");
var d=[];
for(var i=1;i<rows.length;i++){
var r=rows[i].map(function(c){return c.trim()});
while(r.length<nc)r.push("");
d.push(r);
}
if(d.length===0)d=[mk(nc,function(){return""})];
init(d.length,nc,h,d,mk(nc,function(){return"left"}));
}
document.getElementById("csvF").addEventListener("change",function(e){
var f=e.target.files[0];if(!f)return;
var r=new FileReader();
r.onload=function(ev){document.getElementById("csvT").value=ev.target.result;impCSV()};
r.readAsText(f);
});
init(3,3);
