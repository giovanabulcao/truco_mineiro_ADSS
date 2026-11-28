# Gera o diagrama de casos de uso do Truco Mineiro (SVG -> PDF/PNG)
import math
W=1000; RX=150; RY=29; PITCH=70; CX=500
pk=[
 ("Configuração e preparação","#dbe8fb","#7a9fd8",[
  ("UC-024",["Configurar variantes","da partida"],"J"),("UC-001",["Iniciar partida"],"J"),("UC-002",["Formar duplas"],"J"),
  ("UC-019",["Alternar distribuidor","e ordem"],"S"),("UC-003",["Distribuir cartas"],"S"),
  ("UC-015",["Decidir sobre as","cartas recebidas"],"J"),("UC-004",["Visualizar cartas"],"J")]),
 ("Recursos auxiliares","#dcefdc","#7fb27f",[
  ("UC-020",["Enviar sinais","ao parceiro"],"J"),("UC-021",["Reconectar jogador"],"J"),
  ("UC-022",["Consultar regras","da jogada"],"J"),("UC-023",["Consultar histórico","de ações da partida"],"J")]),
 ("Jogabilidade","#fde6d0","#e0a46a",[
  ("UC-005",["Jogar carta"],"J"),("UC-016",["Jogar carta coberta","(fechada)"],"J"),
  ("UC-006",["Pedir truco","(na rodada atual)"],"J"),("UC-009",["Aumentar aposta"],"J"),
  ("UC-007",["Aceitar truco"],"J"),("UC-008",["Correr do truco"],"J")]),
 ("Regras e pontuação","#fdf1c9","#d8be5c",[
  ("UC-017",["Gerenciar Mão de Dez","(ou Onze)"],"J"),("UC-018",["Gerenciar Mão de Ferro"],"S"),
  ("UC-011",["Determinar vencedor","da mão"],"S"),("UC-010",["Determinar vencedor","da rodada"],"S"),
  ("UC-012",["Atualizar pontuação"],"S"),("UC-014",["Encerrar partida"],"S"),("UC-013",["Consultar placar"],"J")])]
# relações (origem, destino, tipo): seta parte da origem e aponta para o destino
rel=[("UC-024","UC-001","extend"),("UC-001","UC-002","include"),("UC-015","UC-003","extend"),
     ("UC-016","UC-005","extend"),("UC-009","UC-006","extend"),
     ("UC-018","UC-011","extend"),("UC-011","UC-010","include"),("UC-011","UC-012","include"),("UC-012","UC-014","include"),
     ("UC-017","UC-011","extend")]
y=70;pos={};boxes=[];S=[]
for title,fill,stroke,ucs in pk:
    h=38+len(ucs)*PITCH+10
    boxes.append((title,fill,stroke,y,h))
    for i,(uid,lines,ac) in enumerate(ucs): pos[uid]=(CX,y+38+PITCH*i+PITCH/2-4,lines,ac)
    y+=h+26
H=y+90
midY=H/2
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif">',
 '<defs><marker id="ar" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="#555"/></marker></defs>',
 f'<rect width="{W}" height="{H}" fill="#fff"/>',
 f'<rect x="150" y="30" width="700" height="{H-60}" rx="6" fill="#fcfcfc" stroke="#555" stroke-width="1.4"/>',
 f'<text x="500" y="54" text-anchor="middle" font-size="16" font-weight="bold" fill="#222">Sistema de Truco Mineiro de Duas Duplas</text>']
for title,fill,stroke,by,bh in boxes:
    o.append(f'<rect x="190" y="{by}" width="620" height="{bh}" rx="5" fill="{fill}" fill-opacity=".75" stroke="{stroke}" stroke-width="1.2"/>')
# atores
def actor(x,label,sub):
    c=f'<g stroke="#222" stroke-width="2" fill="none"><circle cx="{x}" cy="{midY-46}" r="14" fill="#fff"/><line x1="{x}" y1="{midY-32}" x2="{x}" y2="{midY+8}"/><line x1="{x-24}" y1="{midY-20}" x2="{x+24}" y2="{midY-20}"/><line x1="{x}" y1="{midY+8}" x2="{x-20}" y2="{midY+42}"/><line x1="{x}" y1="{midY+8}" x2="{x+20}" y2="{midY+42}"/></g>'
    c+=f'<text x="{x}" y="{midY+62}" text-anchor="middle" font-size="14" font-weight="bold" fill="#222">{label}</text><text x="{x}" y="{midY+78}" text-anchor="middle" font-size="10" fill="#555">{sub}</text>'
    return c
AJ=(70,midY-6);AS=(930,midY-6)
o.append(actor(70,"Jogador","(ator principal)"));o.append(actor(930,"Sistema","(ator do sistema)"))
# associações
for uid,(x,yy,lines,ac) in pos.items():
    if ac=="J": o.append(f'<line x1="{AJ[0]+22}" y1="{AJ[1]}" x2="{x-RX}" y2="{yy}" stroke="#444" stroke-width="1"/>')
    else: o.append(f'<line x1="{AS[0]-22}" y1="{AS[1]}" x2="{x+RX}" y2="{yy}" stroke="#444" stroke-width="1"/>')
# elipses
for uid,(x,yy,lines,ac) in pos.items():
    o.append(f'<ellipse cx="{x}" cy="{yy}" rx="{RX}" ry="{RY}" fill="#fff" stroke="#333" stroke-width="1.3"/>')
    n=len(lines);y0=yy-(n*12)/2+2
    o.append(f'<text x="{x}" y="{y0-3}" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#666">{uid}</text>')
    for k,l in enumerate(lines): o.append(f'<text x="{x}" y="{y0+10+12*k}" text-anchor="middle" font-size="12" fill="#111">{l}</text>')
# relações include/extend
for a,b,tp in rel:
    xa,ya=pos[a][0],pos[a][1];xb,yb=pos[b][0],pos[b][1];d=abs(ya-yb)
    lab=f'«{tp}»'
    if d<=PITCH+1:
        dy=RY if yb>ya else -RY
        o.append(f'<line x1="{xa}" y1="{ya+dy}" x2="{xb}" y2="{yb-dy}" stroke="#555" stroke-width="1.2" stroke-dasharray="5,3" marker-end="url(#ar)"/>')
        o.append(f'<text x="{xa+8}" y="{(ya+yb)/2+4}" font-size="10" font-style="italic" fill="#333">{lab}</text>')
    else:   # arco à direita para pular elipses intermediárias
        ang=math.radians(38);x1=xa+RX*math.cos(ang);y1=ya+(RY*math.sin(ang))*(1 if yb>ya else -1);x2=xb+RX*math.cos(ang);y2=yb-(RY*math.sin(ang))*(1 if yb>ya else -1)
        bx=max(x1,x2)+95;my=(y1+y2)/2
        o.append(f'<path d="M{x1:.1f},{y1:.1f} Q{bx:.1f},{my:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="#555" stroke-width="1.2" stroke-dasharray="5,3" marker-end="url(#ar)"/>')
        o.append(f'<text x="{(x1+x2)/2+ (bx-max(x1,x2))*.55+6:.1f}" y="{my:.1f}" font-size="10" font-style="italic" fill="#333">{lab}</text>')
for title,fill,stroke,by,bh in boxes:
    tw=len(title)*7.4+16
    o.append(f'<rect x="196" y="{by+6}" width="{tw:.0f}" height="24" rx="4" fill="{fill}" stroke="{stroke}" stroke-width=".8"/>')
    o.append(f'<text x="204" y="{by+23}" font-size="13" font-weight="bold" fill="#333">{title}</text>')
# legenda
ly=H-44
o.append(f'<line x1="200" y1="{ly}" x2="250" y2="{ly}" stroke="#444"/><text x="258" y="{ly+4}" font-size="11" fill="#333">associação</text>')
o.append(f'<line x1="350" y1="{ly}" x2="400" y2="{ly}" stroke="#555" stroke-dasharray="5,3" marker-end="url(#ar)"/><text x="408" y="{ly+4}" font-size="11" fill="#333">«include» / «extend» (a seta aponta para o caso de uso base ou incluído)</text>')
o.append('</svg>')
open('../diagrama_casos_de_uso.svg','w',encoding='utf8').write('\n'.join(o))
print(W,H)
