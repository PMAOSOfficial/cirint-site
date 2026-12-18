(()=>{
 const buttons=q=>[...document.querySelectorAll(q)]
 const rail=buttons('.rail button'),steps=buttons('.stage'),choices=buttons('.choices button'),[prev,next]=buttons('.walk button')
 let index=2
 function select(i){
  index=i
  document.querySelector(".repair").hidden=true
  rail.forEach((b,k)=>{b.setAttribute('aria-pressed',k===i);steps[k].hidden=k!==i})
  prev.disabled=i===0
  next.textContent=(i===9?next.dataset.reset:next.dataset.next)+' →'
 }
 rail.forEach((b,i)=>b.onclick=()=>select(i))
 prev.onclick=()=>select(index-1)
 next.onclick=()=>select((index+1)%10)
 choices.forEach((b,i)=>b.onclick=()=>choices.forEach((c,k)=>{
 c.setAttribute('aria-pressed',k===i)
 document.querySelectorAll('.choices + div p')[k].hidden=k!==i
 }))
 function openLink(){
  const n=Number(location.hash.slice(2))
  if(/^#p([1-9]|10)$/.test(location.hash)){
   select(n-1);document.querySelector('#line').scrollIntoView()
  }else select(2)
 }
 document.querySelector('.fault').onclick=()=>{select(3);document.querySelector('.repair').hidden=false}
 document.querySelector('.repair button').onclick=()=>select(4)
 window.addEventListener('hashchange',openLink)
 openLink()
})()
