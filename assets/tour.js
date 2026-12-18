(()=>{
const track=document.querySelector('.track'), all=[...track.children], notes=document.querySelector('.explain').children, play=document.querySelector('.legend button'), link=document.querySelector('.tour a')
let idx=0,timer
function show(i){
 idx=i
 all.forEach((b,j)=>{b.setAttribute('aria-pressed',i===j);notes[j].hidden=i!==j})
 track.style.setProperty('--progress',i*25+'%')
 link.hash='p'+all[i].dataset.step
}
function run(on){
 clearInterval(timer)
 timer=on?setInterval(()=>show((idx+1)%5),5300):null
 play.textContent=on?'Ⅱ  '+play.dataset.stop:'▷  '+play.dataset.run
}
all.forEach((b,i)=>b.onclick=()=>{run(false);show(i)})
play.onclick=()=>run(!timer)
run(!matchMedia('(prefers-reduced-motion: reduce)').matches)
})()
