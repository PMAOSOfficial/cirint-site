from identity import icon
def flow(lang, compact=False):
    zh=lang=='zh'
    labels=['硬件资料','板卡识别','软件适配','独立验证','签名固件','现场反馈'] if zh else ['Hardware','Identify','Adapt','Verify','Firmware','Field feedback']
    s="""<div id="cirint-flow" style="overflow:auto;margin:2rem 0;background:radial-gradient(#d6e3ef 0.8px,transparent 1px) 0 0/16px 16px">
<style>#cirint-flow svg{width:100%;min-width:640px;display:block}#cirint-flow .pulse{stroke:#efffff;stroke-width:4;stroke-dasharray:13 69;filter:drop-shadow(0 0 4px #00afff);animation:ciLight 1.35s linear infinite}@keyframes ciLight{to{stroke-dashoffset:-82}}@media(prefers-reduced-motion:reduce){#cirint-flow .pulse{animation:none}}</style>
<svg viewBox="0 0 900 332" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="600" fill="#061d42" role="img" aria-label="cirint · LABEL">
<rect x="139" y="17" width="622" height="231" rx="20" fill="#f7fbff" stroke="#bfd5e8" stroke-dasharray="5 6"/>
<rect x="338" y="27" width="224" height="66" rx="13" fill="#fff" stroke="#bfd5e8" stroke-width="1.5"/>
<g transform="translate(MARKX 40) scale(.18) translate(-30 -85)">""" + icon + """</g>
<text x="475" y="66" font-family="Menlo,monospace" font-size="TYPESIZE" font-weight="bold">ENGINE_NAME</text>
<g fill="none" stroke="#00afff" stroke-width="7" stroke-linecap="round">
<path id="ciRoute" d="M450 97v32 M92 175h58 M318 175h39 M540 175h39 M747 175h57 M846 216v59q0 20-20 20H74q-20 0-20-20v-59"/>
<use href="#ciRoute" class="pulse"/></g>
<path fill="#00afff" d="M441 123h18l-9 12z M144 166v18l13-9z M351 166v18l13-9z M573 166v18l13-9z M798 166v18l13-9z M45 220h18l-9-13z"/>
<g stroke="#061d42" stroke-width="3" fill="#ffffff" stroke-linejoin="round"><path d="M34 149h28l12 12v40H34z M62 149v12h12 M42 173h24 M42 182h24 M42 191h14"/><rect x="824" y="152" width="44" height="45" rx="5"/><path fill="none" d="m834 174 9 9 15-18 M832 145v7m14-7v7m14-7v7m-28 45v7m14-7v7m14-7v7"/></g>"""
    name='硬件适配引擎' if zh else 'ADAPTATION ENGINE'
    s=s.replace('ENGINE_NAME',name).replace('TYPESIZE','18' if zh else '15').replace('MARKX','371' if zh else '352').replace('cirint · LABEL','cirint · '+name+' · LABEL')
    for i,x in enumerate([54,237,450,663,846,450]):
        if 1<=i<=3:
            color='#00afff' if i==2 else '#ffffff'
            s+=f'<rect x="{x-77}" y="136" width="154" height="78" rx="11" fill="{color}" stroke="#bfd5e8"/>'
            if not compact:
                s+=f'<text x="{x}" y="162" font-size="13" fill="#465c75">{["","P1 – P2","P3 – P4","P5 – P8"][i]}</text>'
        if i==5:s+='<rect x="368" y="277" width="164" height="36" rx="18" fill="#f7fbff"/>'
        y=181 if compact and 1<=i<=3 else [128,192,192,192,128,301][i]
        s+=f'<text x="{x}" y="{y}">{labels[i]}</text>'
    wide=s.replace('LABEL',' → '.join(labels))+'</svg>'
    mobile=wide[wide.index('<svg '):wide.index('<rect x="139"')].replace('900 332','340 438').replace('<svg ','<svg class="portrait" ')
    mobile+='<path d="M150 49V373 M252 395H311Q325 395 325 381V35Q325 22 311 22H252" stroke="#00afff" fill="none" stroke-width="5" id="mobilePath"/><use href="#mobilePath" class="pulse"/><path fill="#00afff" d="M254 15v14l-10-7Z"/>'
    for i,y in enumerate([22,94,236,316,395]):
        fill='#00afff' if i==2 else 'white'
        mobile+=f'<rect x="55" y="{y-21}" width="190" height="42" rx="9" fill="{fill}" stroke="#bdd8ea"/><text x="150" y="{y+6}" font-size="16">{labels[i]}</text>'
        if i:mobile+=f'<path fill="#00afff" d="M143 {y-32}h14l-7 10Z"/>'
    mobile+=f'<rect x="40" y="140" width="220" height="46" rx="10" fill="white" stroke="#bfd5e8"/><g transform="translate(54 152) scale(.11) translate(-30 -85)">{icon}</g><text x="165" y="168" font-size="14">{name}</text><text transform="translate(310 210) rotate(-90)" font-size="14">{labels[5]}</text></svg>'
    return wide+mobile+'</div>' 
