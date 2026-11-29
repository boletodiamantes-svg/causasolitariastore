#!/usr/bin/env python3
import base64, os

def b64font(path):
    return base64.b64encode(open(path,'rb').read()).decode()

inter_r = b64font('/usr/share/fonts/opentype/inter/Inter-Regular.otf')
inter_b = b64font('/usr/share/fonts/opentype/inter/Inter-Bold.otf')
dejavu  = b64font('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf')

def svg_b64(label, bg='#1a1a1a', fg='#555', w=400, h=400):
    s = "<svg xmlns='http://www.w3.org/2000/svg' width='"+str(w)+"' height='"+str(h)+"' viewBox='0 0 "+str(w)+" "+str(h)+"'><rect width='"+str(w)+"' height='"+str(h)+"' fill='"+bg+"'/><text x='"+str(w//2)+"' y='"+str(h//2+5)+"' text-anchor='middle' fill='"+fg+"' font-size='16' font-family='sans-serif'>"+label+"</text></svg>"
    return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()

PRODUCTS = [
    {'id':'mochila','cat':'mochilas','badge':'-60%','hot':True,
     'name':'Mochila Tática 45L','sub':'Oxford 1000D · Sistema MOLLE',
     'old':'R$ 499,90','price':'R$ 189,90','parc':'5× R$ 37,98',
     'tags':['MOLLE','YKK','Oxford 1000D','45L'],
     'colors':['#111111','#3d6b1f','#8b7355'],
     'img1':svg_b64('MOCHILA TÁTICA 45L','#1a1a1a','#555'),
     'img2':svg_b64('MOCHILA VERDE','#1a2a1a','#4a7a4a')},
    {'id':'calca','cat':'roupas','badge':'-55%','hot':False,
     'name':'Calça Tática Rip-Stop','sub':'Combat Field · Multi-bolso',
     'old':'R$ 349,90','price':'R$ 159,90','parc':'4× R$ 39,97',
     'tags':['Rip-Stop','Cargo','Stretch'],
     'colors':['#111111','#8b7355','#6b7c5e'],
     'img1':svg_b64('CALÇA TÁTICA RIP-STOP','#1a1a1a','#555'),
     'img2':svg_b64('CALÇA CAQUI','#2a2010','#8b7355')},
    {'id':'bota','cat':'calcados','badge':'-65%','hot':True,
     'name':'Bota Tática Desert 8"','sub':'Couro Nobuck · Sola Vibram',
     'old':'R$ 689,90','price':'R$ 249,90','parc':'6× R$ 41,65',
     'tags':['Nobuck','Vibram','8 pol.'],
     'colors':['#5c3d1e','#c4a882','#111111'],
     'img1':svg_b64('BOTA TÁTICA DESERT','#2a1a0a','#8b6040'),
     'img2':svg_b64('BOTA AREIA','#3a2a1a','#c4a882')},
    {'id':'camisa','cat':'roupas','badge':'-50%','hot':False,
     'name':'Camisa Pesca UV50+','sub':'Dry-Fit · Proteção Solar Máxima',
     'old':'R$ 199,90','price':'R$ 89,90','parc':'3× R$ 29,96',
     'tags':['UV50+','Dry-fit','Anti-odor'],
     'colors':['#dddddd','#1a3a5c','#555555'],
     'img1':svg_b64('CAMISA PESCA UV50+','#0a1a2a','#3a6a9a'),
     'img2':svg_b64('CAMISA BRANCA','#2a2a2a','#aaaaaa')},
    {'id':'jaqueta','cat':'roupas','badge':'-58%','hot':True,
     'name':'Jaqueta Softshell Tática','sub':'Windproof · 3 Camadas',
     'old':'R$ 599,90','price':'R$ 249,90','parc':'6× R$ 41,65',
     'tags':['Windproof','Softshell','4-Way Stretch'],
     'colors':['#111111','#3d6b1f','#444444'],
     'img1':svg_b64('JAQUETA SOFTSHELL','#111111','#555'),
     'img2':svg_b64('JAQUETA VERDE','#1a2a1a','#4a7a4a')},
    {'id':'chapeu','cat':'acessorios','badge':'-45%','hot':False,
     'name':'Chapéu Tático Aba Larga','sub':'UV50+ · Ajuste Militar',
     'old':'R$ 149,90','price':'R$ 69,90','parc':'2× R$ 34,95',
     'tags':['UV50+','Aba 7cm','Ajuste Rápido'],
     'colors':['#8b7355','#111111','#3d6b1f'],
     'img1':svg_b64('CHAPÉU ABA LARGA','#3a2a1a','#8b7355'),
     'img2':svg_b64('CHAPÉU PRETO','#111111','#555')},
]

def card(p):
    tags = ''.join('<span class="tag">'+t+'</span>' for t in p['tags'])
    swatches = ''.join('<span class="swatch" style="background:'+c+'"></span>' for c in p['colors'])
    hot_badge = '<span class="badge-hot">🔥 MAIS VENDIDO</span>' if p['hot'] else ''
    return '''
    <div class="card" data-cat="'''+p['cat']+'''">
      <div class="card-img-wrap">
        <span class="badge-pct">'''+p['badge']+'''</span>
        '''+hot_badge+'''
        <img class="card-img main-img" src="'''+p['img1']+'''" alt="'''+p['name']+'''"/>
        <img class="card-img alt-img" src="'''+p['img2']+'''" alt="'''+p['name']+''' alternativo"/>
      </div>
      <div class="card-body">
        <div class="card-tags">'''+tags+'''</div>
        <h3 class="card-name">'''+p['name']+'''</h3>
        <p class="card-sub">'''+p['sub']+'''</p>
        <div class="card-colors">'''+swatches+'''</div>
        <div class="card-preco">
          <span class="preco-de">'''+p['old']+'''</span>
          <span class="preco-por">'''+p['price']+'''</span>
        </div>
        <span class="preco-parc">'''+p['parc']+''' sem juros</span>
        <button class="btn-buy">🛒 Comprar Agora</button>
      </div>
    </div>'''

cards_html = '\n'.join(card(p) for p in PRODUCTS)

CSS = '''
@font-face{font-family:'Inter';font-weight:400;src:url('data:font/otf;base64,'''+inter_r+'''') format('opentype');}
@font-face{font-family:'Inter';font-weight:700;src:url('data:font/otf;base64,'''+inter_b+'''') format('opentype');}
@font-face{font-family:'Barlow';font-weight:800;src:url('data:font/ttf;base64,'''+dejavu+'''') format('truetype');}

*,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
html{font-size:16px;}
body{font-family:'Inter',sans-serif;background:#0d0d0d;color:#e8e8e8;min-height:100vh;}

/* TOPO */
.topbar{background:#111;border-bottom:1px solid #222;padding:12px 24px;display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:100;}
.logo{font-family:'Barlow',sans-serif;font-size:22px;font-weight:800;letter-spacing:.06em;color:#fff;text-transform:uppercase;}
.logo em{color:#e85d04;font-style:normal;}
.topbar-right{font-size:11px;color:#555;text-align:right;line-height:1.6;}

/* HERO */
.hero{background:linear-gradient(135deg,#0d0d0d 0%,#1a0800 60%,#0d0d0d 100%);padding:56px 24px;text-align:center;border-bottom:2px solid #e85d04;}
.hero h1{font-family:'Barlow',sans-serif;font-size:clamp(28px,6vw,56px);font-weight:800;text-transform:uppercase;letter-spacing:.04em;line-height:1.1;color:#fff;}
.hero h1 em{color:#e85d04;font-style:normal;}
.hero-sub{font-size:13px;color:#888;margin-top:14px;letter-spacing:.07em;text-transform:uppercase;}
.hero-pills{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:22px;}
.pill{background:#1a1a1a;border:1px solid #2a2a2a;border-radius:2px;padding:7px 16px;font-size:12px;color:#bbb;letter-spacing:.04em;}
.pill strong{color:#e85d04;}

/* MAIN */
.main{padding:40px 24px;max-width:1240px;margin:0 auto;}
.section-head{font-family:'Barlow',sans-serif;font-size:clamp(16px,2.5vw,22px);font-weight:800;text-transform:uppercase;letter-spacing:.07em;color:#fff;margin-bottom:20px;display:flex;align-items:center;gap:14px;}
.section-head::after{content:'';flex:1;height:1px;background:linear-gradient(to right,#e85d04,transparent);}

/* TABS */
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:28px;}
.tab{background:#1a1a1a;border:1px solid #252525;color:#888;font-family:'Inter',sans-serif;font-size:11px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:9px 18px;cursor:pointer;border-radius:0;transition:border-color .15s,color .15s,background .15s;}
.tab:hover{border-color:#e85d04;color:#e85d04;}
.tab.active{background:#e85d04;border-color:#e85d04;color:#fff;}

/* GRID */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px;}

/* CARD */
.card{background:#111;border:1px solid #1e1e1e;display:flex;flex-direction:column;cursor:pointer;transition:border-color .2s,transform .2s,box-shadow .2s;}
.card:hover{border-color:#e85d04;transform:translateY(-3px);box-shadow:0 10px 36px rgba(232,93,4,.2);}

.card-img-wrap{position:relative;background:#181818;aspect-ratio:1/1;overflow:hidden;}
.card-img{width:100%;height:100%;object-fit:cover;display:block;transition:opacity .35s;}
.alt-img{position:absolute;inset:0;opacity:0;}
.card:hover .alt-img{opacity:1;}
.card:hover .main-img{opacity:0;}

.badge-pct{position:absolute;top:10px;left:10px;z-index:2;background:#e85d04;color:#fff;font-family:'Barlow',sans-serif;font-size:19px;font-weight:800;padding:4px 10px;line-height:1;}
.badge-hot{position:absolute;top:10px;right:10px;z-index:2;background:#2d5a1a;color:#a8e878;font-size:10px;font-weight:700;padding:4px 8px;letter-spacing:.04em;}

.card-body{padding:14px;display:flex;flex-direction:column;gap:8px;flex:1;}
.card-tags{display:flex;gap:4px;flex-wrap:wrap;}
.tag{font-size:10px;font-weight:700;letter-spacing:.07em;color:#666;border:1px solid #222;padding:2px 7px;text-transform:uppercase;}
.card-name{font-family:'Barlow',sans-serif;font-size:16px;font-weight:800;line-height:1.2;color:#fff;text-transform:uppercase;letter-spacing:.02em;}
.card-sub{font-size:12px;color:#666;line-height:1.4;}
.card-colors{display:flex;gap:5px;align-items:center;}
.swatch{width:14px;height:14px;border-radius:50%;border:1.5px solid #2a2a2a;display:inline-block;transition:border-color .15s,transform .15s;}
.swatch:hover{border-color:#e85d04;transform:scale(1.3);}
.card-preco{display:flex;align-items:baseline;gap:9px;}
.preco-de{font-size:12px;color:#444;text-decoration:line-through;}
.preco-por{font-size:22px;font-weight:700;color:#e85d04;line-height:1;}
.preco-parc{font-size:11px;color:#555;}
.btn-buy{margin-top:4px;background:#e85d04;border:none;color:#fff;font-family:'Barlow',sans-serif;font-size:13px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;padding:13px;cursor:pointer;transition:background .18s;width:100%;}
.btn-buy:hover{background:#c94f00;}

/* FOOTER */
.footer{background:#090909;border-top:1px solid #161616;padding:28px 24px;text-align:center;color:#333;font-size:11px;letter-spacing:.05em;}
.footer strong{color:#e85d04;}

/* RESPONSIVE */
@media(max-width:600px){
  .grid{grid-template-columns:repeat(2,1fr);gap:10px;}
  .card-body{padding:10px;}
  .card-name{font-size:13px;}
  .preco-por{font-size:18px;}
  .btn-buy{font-size:11px;padding:11px;}
}
@media(max-width:340px){
  .grid{grid-template-columns:1fr;}
}
'''

JS = '''
(function(){
  var tabs = document.querySelectorAll('.tab');
  var cards = document.querySelectorAll('.card');
  tabs.forEach(function(tab){
    tab.addEventListener('click', function(){
      tabs.forEach(function(t){t.classList.remove('active');});
      tab.classList.add('active');
      var cat = tab.dataset.cat;
      cards.forEach(function(c){
        c.style.display=(cat==='all'||c.dataset.cat===cat)?'':'none';
      });
    });
  });
})();
'''

HTML = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Causa Solidária — Loja Tática</title>
<style>'''+CSS+'''</style>
</head>
<body>

<header class="topbar">
  <div>
    <div class="logo">Causa <em>Solidária</em></div>
  </div>
  <div class="topbar-right">Frete grátis acima de R$299<br>Entrega em todo Brasil</div>
</header>

<section class="hero">
  <h1>EQUIPAMENTO TÁTICO<br><em>PREÇO DE FÁBRICA</em></h1>
  <p class="hero-sub">Importado direto · Sem atravessador · Estoque limitado</p>
  <div class="hero-pills">
    <div class="pill">🛡️ <strong>Oxford 1000D</strong> Militar</div>
    <div class="pill">🎣 <strong>UV50+</strong> Pesca</div>
    <div class="pill">👟 <strong>Vibram</strong> Combat</div>
    <div class="pill">🚚 Frete Grátis <strong>&gt; R$299</strong></div>
  </div>
</section>

<main class="main">
  <h2 class="section-head">Produtos em Destaque</h2>

  <div class="tabs">
    <button class="tab active" data-cat="all">Todos</button>
    <button class="tab" data-cat="mochilas">Mochilas</button>
    <button class="tab" data-cat="calcados">Calçados</button>
    <button class="tab" data-cat="roupas">Roupas</button>
    <button class="tab" data-cat="acessorios">Acessórios</button>
  </div>

  <div class="grid" id="grid">
'''+cards_html+'''
  </div>
</main>

<footer class="footer">
  <strong>Causa Solidária</strong> — Importados táticos e pesca · Preço de liquidação<br>
  Todos os produtos importados diretamente da fábrica.
</footer>

<script>'''+JS+'''</script>
</body>
</html>'''

out = '/home/claude/causasolidaria/preview_v6.html'
open(out, 'w', encoding='utf-8').write(HTML)
sz = os.path.getsize(out)
print('OK:', out)
print('Tamanho:', sz//1024, 'KB')
print('Cards:', HTML.count('class="card"'))
