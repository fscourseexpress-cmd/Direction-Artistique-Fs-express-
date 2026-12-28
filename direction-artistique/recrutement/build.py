"""Flyer recrutement livreurs : A4 paysage, 2 exemplaires A5 côte à côte. Usage : python3 build.py && node export.js"""
PIN='<svg class="pin" viewBox="0 0 24 24"><path fill="currentColor" fill-rule="evenodd" d="M12 1C7.6 1 4 4.6 4 9c0 6 8 14 8 14s8-8 8-14c0-4.4-3.6-8-8-8zm0 11a3 3 0 1 1 0-6 3 3 0 0 1 0 6z"/></svg>'
CK='<svg class="ic" viewBox="0 0 26 26"><path fill="#c8242f" d="M0 0h26v26H0z"/><path d="M7.5 13.5l3.7 3.6 7.3-7.6" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PL='<svg class="ic" viewBox="0 0 26 26"><path fill="#fff" stroke="#0e5fa8" stroke-width="2.2" d="M1.1 1.1h23.8v23.8H1.1z"/><path d="M13 7.5v11M7.5 13h11" stroke="#0e5fa8" stroke-width="2.2" stroke-linecap="round"/></svg>'
TEL="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.200.2 2.400.6 3.600.1.3 0 .7-.2 1z"
WA=f'<svg class="rd" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#25d366"/><path d="M5.400 18.600l.95-3.400a6.700 6.700 0 1 1 2.500 2.450z" fill="none" stroke="#fff" stroke-width="1.500" stroke-linejoin="round"/><path transform="translate(7.700 7.400) scale(.37)" fill="#fff" d="{TEL}"/></svg>'
PH=f'<svg class="rd" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#fff"/><path transform="translate(5.300 5.300) scale(.56)" fill="#0e5fa8" d="{TEL}"/></svg>'
li=lambda ic,xs:''.join(f'<li>{ic}<span>{x}</span></li>' for x in xs)
F=f'''<section class="flyer">
<header><img src="../assets/logo-fs-express.jpg" alt="FS Express"><b>ON RECRUTE</b></header>
<h1>DEVIENS LIVREUR<br>PARTENAIRE</h1>
<p class="ville">{PIN}YAOUNDÉ</p>
<p class="acc">Tu as déjà ta moto ? <em>Transforme-la en revenu.</em></p>
<div class="prix"><strong>1 000 FCFA</strong><span>minimum<br>par course</span></div>
<div class="cols"><div><h2>LES CONDITIONS</h2><ul class="g">{li(CK,["Pièce d'identité valide","Permis de conduire moto","Moto immatriculée et assurée","Un numéro Orange Money à ton nom"])}</ul></div>
<div><h2>CE QU'ON T'OFFRE</h2><ul>{li(PL,["<b>Paie chaque semaine</b> par Orange Money","<b>Sac et tenue</b> FS Express fournis","<b>Tu évolues :</b> plus tu es sérieux, plus tu gagnes"])}</ul></div></div>
<p class="auto">AUTORISATION DE CIRCULER 100% GRATUITE</p>
<footer><div><p class="adr">{PIN}Messamendongo, immeuble Vision Finance</p><p class="hr">Du lundi au vendredi, de 10 h à 16 h</p></div>
<div class="ct"><p>{WA}{PH}WHATSAPP / APPEL</p><strong>642 35 08 74</strong></div></footer>
</section>'''
CSS='''@font-face{font-family:Oswald;src:url(fonts/oswald-latin-wght-normal.woff2);font-weight:200 700}
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{font-size:calc(148.5mm / 86.4)} /* 1rem = 10 unités de l'affiche d'origine (864 de large) */
body{width:297mm;height:210mm;display:flex;position:relative;overflow:hidden;background:#fff;font-family:Inter,sans-serif;color:#10222f;-webkit-print-color-adjust:exact}
.flyer{width:148.5mm;height:210mm;position:relative;padding:5.4rem 4rem 0}
.coupe{position:absolute;left:148.5mm;top:0;height:9mm;border-left:.2mm dashed #888}
header{display:flex;justify-content:space-between;align-items:center}
header img{height:10.4rem;margin-left:-1.2rem}
header b{background:#c8242f;color:#fff;font:600 3rem/1 Oswald;letter-spacing:.15rem;padding:.9rem 1.8rem}
h1{font:700 10rem/1.02 Oswald;color:#c8242f;margin-top:3.4rem;white-space:nowrap}
.pin{height:1.05em;width:1.05em;vertical-align:-.17em}
.ville{color:#0e5fa8;font-weight:700;font-size:3.5rem;letter-spacing:.3rem;margin-top:1.6rem;line-height:1.2}
.ville .pin{color:#c8242f;margin-right:.7rem}
.acc{font-weight:700;font-size:2.5rem;margin-top:1.3rem}.acc em{font-style:normal;color:#c8242f}
.prix{background:#c8242f;color:#fff;display:flex;align-items:center;gap:1.4rem;height:9.8rem;padding:0 1.6rem;margin-top:3.8rem}
.prix strong{font:700 7.4rem/1 Oswald}.prix span{font-weight:700;font-size:3.2rem;line-height:1.12}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:3.2rem;margin-top:4.2rem}
h2{font:600 3.8rem/1.2 Oswald;color:#0e5fa8;border-bottom:.25rem solid;padding-bottom:.4rem;margin-bottom:1.6rem}
ul{list-style:none}li{display:flex;gap:1.2rem;font-size:2.2rem;line-height:1.2;margin-bottom:1.7rem;font-weight:500}
.g li{font-weight:600}li b{font-weight:700}.ic{width:2.6rem;height:2.6rem;flex:none}
.auto{position:absolute;left:0;right:0;bottom:16.4rem;text-align:center;font:600 4rem/1.2 Oswald;color:#c8242f;white-space:nowrap}
footer{position:absolute;left:0;right:0;bottom:0;height:12.4rem;background:#0e5fa8;color:#fff;padding:0 4rem;display:flex;justify-content:space-between;align-items:center}
.adr{font-weight:700;font-size:2.12rem;white-space:nowrap}.adr .pin{margin-right:.7rem}.hr{font-size:1.8rem;margin-top:.8rem}
.ct{text-align:right}.ct p{display:flex;align-items:center;justify-content:flex-end;gap:.7rem;font-weight:700;font-size:1.45rem;letter-spacing:.15rem}
.rd{width:2.5rem;height:2.5rem}.ct strong{display:block;font:600 4.4rem/1.15 Oswald;white-space:nowrap}'''
open('flyer-a4-double.html','w').write(f'<!DOCTYPE html><html lang="fr"><meta charset="utf-8"><title>Flyer recrutement livreurs</title><style>{CSS}</style><body>{F}{F}<i class="coupe"></i></body></html>')
