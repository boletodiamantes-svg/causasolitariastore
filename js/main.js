// ─── DADOS DOS PRODUTOS ───────────────────────────────────────────────────────

const PRODUTOS = {
  mochila: {
    id: 'mochila',
    categoria: '🎒 Tático · Militar · Outdoor',
    nome: 'Mochila Tática 45L',
    desc: 'Material Oxford 1000D resistente à água. Sistema MOLLE, suporte para hidratação, múltiplos compartimentos. Usada por militares e aventureiros em operações de campo.',
    precoDe: 'R$149,90',
    precoPor: 'R$59,90',
    precoNum: 59.90,
    precoDeNum: 149.90,
    pix: 'R$57,50 no PIX (desconto de 4%)',
    parcela: 'ou 3x de R$19,97 sem juros',
    stockPct: 78,
    stockLabel: '⚠️ Apenas 7 unidades restantes',
    rating: '4.9',
    ratingCount: '247 avaliações',
    vendidos: '+1.200 vendidos',
    imgs: ['img/mochila-preta.jpg','img/mochila-verde.jpg','img/mochila-caqui.jpg'],
    cores: [{cls:'preto',nome:'Preto'},{cls:'verde',nome:'Verde Militar'},{cls:'caqui',nome:'Cáqui'}],
    specs: [
      ['Capacidade', '45 Litros'],
      ['Material', 'Oxford 1000D'],
      ['Resistência', 'Impermeável à água'],
      ['Sistema', 'MOLLE (acessórios externos)'],
      ['Suporte hydra', 'Sim — compartimento dedicado'],
      ['Compartimentos', '3 principais + 4 bolsos laterais'],
      ['Reforço', 'Alças acolchoadas e costas ventiladas'],
      ['Cores', 'Preto, Verde Militar, Cáqui'],
      ['Origem', 'Importado diretamente da China'],
    ],
    reviews: [
      { inicial:'R', nome:'Rodrigo M.', local:'São Paulo, SP', estrelas:5, data:'Nov 2024', texto:'Mochila resistente demais, usei em três trilhas e continua como nova. O sistema MOLLE é o diferencial — dá pra encaixar de tudo. Vale muito pelo preço absurdo que paguei.', curtidas:34 },
      { inicial:'J', nome:'Jonas F.', local:'Curitiba, PR', estrelas:5, data:'Out 2024', texto:'Comprei com desconfiança pelo preço baixo. Chegou em 8 dias, embalagem caprichada. O material é sério, igual a mochilas que vi custando R$300 em outras lojas. Recomendo sem hesitar.', curtidas:28 },
      { inicial:'P', nome:'Paulo R.', local:'Brasília, DF', estrelas:5, data:'Out 2024', texto:'Uso na trilha toda semana. Suporte de hidratação funciona perfeitamente. As alças não machucam nem no dia inteiro andando. Já indiquei pra cinco amigos.', curtidas:19 },
      { inicial:'T', nome:'Thiago N.', local:'Porto Alegre, RS', estrelas:4, data:'Set 2024', texto:'Muito boa. Só tirei uma estrela porque queria mais opções de cor, mas a qualidade é excelente. Fecho resistente e costuras reforçadas. Recomendo.', curtidas:11 },
    ],
    ratingBars: [78, 15, 5, 1, 1],
  },
  calca: {
    id: 'calca',
    categoria: '👖 Tático · Cargo · Trabalho',
    nome: 'Calça Cargo Tática',
    desc: 'Tecido ripstop reforçado, 6 bolsos estratégicos com fecho resistente, elástico na cintura com regulagem. Resistente a rasgos e abrasão. Para campo, trabalho e uso diário intenso.',
    precoDe: 'R$179,90',
    precoPor: 'R$69,90',
    precoNum: 69.90,
    precoDeNum: 179.90,
    pix: 'R$67,10 no PIX (desconto de 4%)',
    parcela: 'ou 3x de R$23,30 sem juros',
    stockPct: 65,
    stockLabel: '⚠️ Apenas 12 unidades restantes',
    rating: '4.8',
    ratingCount: '189 avaliações',
    vendidos: '+980 vendidos',
    imgs: ['img/calca-preta.jpg','img/calca-verde.jpg','img/calca-caqui.jpg'],
    cores: [{cls:'preto',nome:'Preto'},{cls:'verde',nome:'Verde Militar'},{cls:'caqui',nome:'Cáqui'}],
    specs: [
      ['Material', 'Ripstop reforçado'],
      ['Bolsos', '6 bolsos (2 laterais, 2 cargo, 2 traseiros)'],
      ['Cintura', 'Elástico com regulagem ajustável'],
      ['Resistência', 'Anti-rasgão e anti-abrasão'],
      ['Fecho bolsos', 'Velcro resistente'],
      ['Fit', 'Corte reto — confortável em campo'],
      ['Cores', 'Preto, Verde Militar, Cáqui'],
      ['Tamanhos', 'P ao GGG (consultar tabela)'],
      ['Origem', 'Importado diretamente da China'],
    ],
    reviews: [
      { inicial:'F', nome:'Felipe A.', local:'Belo Horizonte, MG', estrelas:5, data:'Nov 2024', texto:'Tecido top, bolsos no lugar certo e não rasgou nem no serviço pesado. Comprei mais uma pro meu irmão que trabalha em obra — ele adorou também.', curtidas:41 },
      { inicial:'D', nome:'Diego S.', local:'Manaus, AM', estrelas:5, data:'Nov 2024', texto:'Uso em campo de segunda a sexta. O ripstop aguenta tudo — galhos, lama, trabalho pesado. E ainda é confortável de usar o dia inteiro. Preço impossível de bater.', curtidas:27 },
      { inicial:'G', nome:'Gabriel M.', local:'Recife, PE', estrelas:5, data:'Out 2024', texto:'Os bolsos laterais cargo são do tamanho certo — cabem celular grande, faca e até um rádio pequeno. Cintura regulável é diferencial pra quem tem tamanho intermediário.', curtidas:18 },
      { inicial:'V', nome:'Vitor H.', local:'Florianópolis, SC', estrelas:4, data:'Out 2024', texto:'Muito boa qualidade. Lavei cinco vezes e não desbotou. A cor preta continua firme. Tirei uma estrela porque o tamanho ficou um pouco grande — peça um número abaixo.', curtidas:14 },
    ],
    ratingBars: [72, 18, 7, 2, 1],
  },
  bota: {
    id: 'bota',
    categoria: '👢 Tático · Campo · Trilha',
    nome: 'Bota Tática de Campo',
    desc: 'Couro sintético de alta resistência, solado antiderrapante vulcanizado, biqueira reforçada e cano alto para proteção do tornozelo. Padrão militar de qualidade em terrenos difíceis.',
    precoDe: 'R$109,90',
    precoPor: 'R$49,70',
    precoNum: 49.70,
    precoDeNum: 109.90,
    pix: 'R$47,71 no PIX (desconto de 4%)',
    parcela: 'ou 3x de R$16,57 sem juros',
    stockPct: 82,
    stockLabel: '🚨 Últimas 5 unidades!',
    rating: '4.9',
    ratingCount: '312 avaliações',
    vendidos: '+1.500 vendidos',
    imgs: ['img/bota-preta.jpg','img/bota-marrom.jpg','img/bota-areia.jpg'],
    cores: [{cls:'preto',nome:'Preto'},{cls:'marrom',nome:'Marrom'},{cls:'areia',nome:'Areia'}],
    specs: [
      ['Material externo', 'Couro sintético de alta resistência'],
      ['Solado', 'Antiderrapante vulcanizado'],
      ['Biqueira', 'Reforçada — proteção contra impacto'],
      ['Cano', 'Alto — proteção total do tornozelo'],
      ['Interior', 'Palmilha acolchoada removível'],
      ['Fechamento', 'Cadarço duplo reforçado'],
      ['Cores', 'Preto, Marrom, Areia'],
      ['Numeração', '37 ao 45'],
      ['Origem', 'Importado diretamente da China'],
    ],
    reviews: [
      { inicial:'C', nome:'Carlos D.', local:'Campo Grande, MS', estrelas:5, data:'Nov 2024', texto:'Uso em campo todo fim de semana. Tornozelo protegido e o solado não escorrega nem na lama. Já lavei várias vezes e continua firme. Recomendo demais.', curtidas:52 },
      { inicial:'L', nome:'Leandro K.', local:'Goiânia, GO', estrelas:5, data:'Nov 2024', texto:'Comprei com medo de ser aquelas botas baratas que desmontam em dois meses. Estou no quarto mês usando toda semana em trilhas e nada. Excelente.', curtidas:38 },
      { inicial:'A', nome:'Alessandro F.', local:'Belém, PA', estrelas:5, data:'Out 2024', texto:'O solado antiderrapante funciona de verdade — testei em barro e pedra molhada. Nunca escorregou. A palmilha é confortável até pra usar o dia inteiro.', curtidas:29 },
      { inicial:'M', nome:'Matheus B.', local:'Salvador, BA', estrelas:5, data:'Set 2024', texto:'Já recomendei pra toda a turma de trilha. Todo mundo comprou e ficou satisfeito. Pelo preço que pagamos, é impossível reclamar. Vale três vezes mais.', curtidas:22 },
    ],
    ratingBars: [85, 10, 3, 1, 1],
  },
  pesca: {
    id: 'pesca',
    categoria: '🐟 Pesca · Outdoor · Proteção Solar',
    nome: 'Conjunto de Pesca UV50+',
    desc: 'Camisa manga longa + calça. Proteção solar UPF 50+, secagem rápida em 20 minutos, tecido respirável microporoso. Ideal para horas na beira d\'água sem queimar a pele.',
    precoDe: 'R$420,00',
    precoPor: 'R$199,90',
    precoNum: 199.90,
    precoDeNum: 420.00,
    pix: 'R$191,90 no PIX (desconto de 4%)',
    parcela: 'ou 3x de R$66,63 sem juros',
    stockPct: 70,
    stockLabel: '⚠️ Apenas 9 conjuntos disponíveis',
    rating: '5.0',
    ratingCount: '98 avaliações',
    vendidos: '+430 vendidos',
    imgs: ['img/pesca-preta.jpg','img/pesca-verde.jpg','img/pesca-caqui.jpg'],
    cores: [{cls:'preto',nome:'Preto'},{cls:'verde',nome:'Verde'},{cls:'caqui',nome:'Cáqui'}],
    specs: [
      ['Conjunto', 'Camisa manga longa + Calça'],
      ['Proteção UV', 'UPF 50+ (bloqueio total)'],
      ['Secagem', 'Rápida — aprox. 20 minutos'],
      ['Tecido', 'Microporoso respirável'],
      ['Costuras', 'Reforçadas e planas (anti-irritação)'],
      ['Bolsos camisa', '2 bolsos com zíper'],
      ['Bolsos calça', '4 bolsos multiuso'],
      ['Cores', 'Preto, Verde, Cáqui'],
      ['Tamanhos', 'P ao GGG'],
      ['Origem', 'Importado diretamente da China'],
    ],
    reviews: [
      { inicial:'M', nome:'Márcio P.', local:'Cuiabá, MT', estrelas:5, data:'Nov 2024', texto:'Pescando o dia inteiro no sol forte de Cuiabá e não queimei nada. Tecido fresco e seca rápido quando molha. O preço não tem explicação — parece erro.', curtidas:63 },
      { inicial:'W', nome:'Wellington C.', local:'Palmas, TO', estrelas:5, data:'Nov 2024', texto:'Uso na pesca do Tocantins onde o sol é brabo. Com esse conjunto, 8 horas no barco sem problema. A camisa não esquenta mesmo com sol direto. Vale cada centavo.', curtidas:47 },
      { inicial:'E', nome:'Eduardo L.', local:'Foz do Iguaçu, PR', estrelas:5, data:'Out 2024', texto:'Já testei conjuntos de pesca que custam R$600 e esse da Causa Solidária ganha em respirabilidade. Tecido mais leve e as costuras planas não irritam. Impressionante.', curtidas:35 },
      { inicial:'R', nome:'Roberto A.', local:'Maceió, AL', estrelas:5, data:'Set 2024', texto:'Comprei dois conjuntos — um pra mim e um pro meu filho. Os dois adoraram. Lavagem fácil, não amassa, não desbota. Já pedi mais duas unidades como presente.', curtidas:21 },
    ],
    ratingBars: [92, 6, 2, 0, 0],
  },
  jaqueta: {
    id: 'jaqueta',
    categoria: '🧥 Tático · Softshell · Frio',
    nome: 'Jaqueta Tática Softshell',
    desc: 'Softshell de alta performance com forro polar interno, impermeável ao vento e chuva leve. Múltiplos bolsos com zíper, ajuste de punho e barra. Para missões em clima adverso.',
    precoDe: 'R$179,90',
    precoPor: 'R$69,70',
    precoNum: 69.70,
    precoDeNum: 179.90,
    pix: 'R$66,91 no PIX (desconto de 4%)',
    parcela: 'ou 3x de R$23,23 sem juros',
    stockPct: 60,
    stockLabel: '⚠️ Apenas 15 unidades restantes',
    rating: '4.8',
    ratingCount: '156 avaliações',
    vendidos: '+720 vendidos',
    imgs: ['img/jaqueta-preta.jpg','img/jaqueta-verde.jpg','img/jaqueta-caqui.jpg'],
    cores: [{cls:'preto',nome:'Preto'},{cls:'verde',nome:'Verde Militar'},{cls:'caqui',nome:'Cáqui'}],
    specs: [
      ['Tipo', 'Softshell tático'],
      ['Forro', 'Polar interno — 300g/m²'],
      ['Impermeabilidade', 'Vento e chuva leve (DWR coating)'],
      ['Bolsos externos', '2 peitorais + 2 laterais com zíper'],
      ['Bolso interno', '1 bolso seguro para documentos'],
      ['Punho', 'Ajuste por velcro'],
      ['Barra', 'Ajuste por cordão interno'],
      ['Cores', 'Preto, Verde Militar, Cáqui'],
      ['Tamanhos', 'P ao GGG'],
      ['Origem', 'Importado diretamente da China'],
    ],
    reviews: [
      { inicial:'A', nome:'André S.', local:'Serra Gaúcha, RS', estrelas:5, data:'Nov 2024', texto:'Frio de 8°C e fiquei quente o dia todo. O forro polar de verdade — não aquele fininho que não aquece. Excelente custo-benefício, impossível achar igual por esse preço.', curtidas:44 },
      { inicial:'B', nome:'Bruno T.', local:'São Paulo, SP', estrelas:5, data:'Out 2024', texto:'Uso pra andar de moto no inverno paulistano. Para o vento perfeitamente. O softshell externo é de qualidade — não amassou depois de meses de uso. Recomendo.', curtidas:31 },
      { inicial:'H', nome:'Henrique L.', local:'Campinas, SP', estrelas:5, data:'Out 2024', texto:'Os bolsos com zíper são sólidos — trava gostoso e abre fácil mesmo com luva. O ajuste do punho evita o vento entrar. Jaqueta bem pensada para quem usa de verdade.', curtidas:23 },
      { inicial:'K', nome:'Kevin M.', local:'Florianópolis, SC', estrelas:4, data:'Set 2024', texto:'Muito boa para o frio de Floripa. Tirei uma estrela só porque queria um capuz, mas sem ele o custo caiu e a qualidade se manteve. Comprei mais uma para meu pai.', curtidas:17 },
    ],
    ratingBars: [75, 16, 6, 2, 1],
  },
  chapeu: {
    id: 'chapeu',
    categoria: '🎩 Tático · Pesca · Proteção Solar',
    nome: 'Chapéu Tático Aba Larga',
    desc: 'Aba larga 360° com proteção solar total, regulagem de tamanho por cadarço interno, material respirável e lavável. Essencial para campo, pesca e trabalho prolongado ao ar livre.',
    precoDe: 'R$49,90',
    precoPor: 'R$19,90',
    precoNum: 19.90,
    precoDeNum: 49.90,
    pix: 'R$19,10 no PIX (desconto de 4%)',
    parcela: 'ou 3x de R$6,63 sem juros',
    stockPct: 55,
    stockLabel: '⚠️ Apenas 20 unidades restantes',
    rating: '4.9',
    ratingCount: '203 avaliações',
    vendidos: '+2.100 vendidos',
    imgs: ['img/chapeu-preto.jpg','img/chapeu-verde.jpg','img/chapeu-caqui.jpg'],
    cores: [{cls:'preto',nome:'Preto'},{cls:'verde',nome:'Verde Militar'},{cls:'caqui',nome:'Cáqui'}],
    specs: [
      ['Aba', '360° — proteção total'],
      ['Proteção UV', 'UPF 40+'],
      ['Regulagem', 'Cadarço interno ajustável'],
      ['Material', 'Nylon respirável de secagem rápida'],
      ['Lavagem', 'Pode lavar normalmente'],
      ['Dobramento', 'Dobrável — cabe no bolso'],
      ['Alça', 'Fita de queixo incluída'],
      ['Cores', 'Preto, Verde Militar, Cáqui'],
      ['Origem', 'Importado diretamente da China'],
    ],
    reviews: [
      { inicial:'L', nome:'Lucas T.', local:'Mato Grosso do Sul', estrelas:5, data:'Nov 2024', texto:'Uso pra pesca e pra trabalhar na roça. A aba cobre tudo e o ajuste é perfeito. Já pedi dois na mesma semana — um pro serviço e um pra trilha.', curtidas:57 },
      { inicial:'S', nome:'Sandro V.', local:'Ribeirão Preto, SP', estrelas:5, data:'Nov 2024', texto:'Testei vários chapéus de pesca — esse aqui pelo preço que custa supera muita coisa que custa R$80, R$100. A aba 360° faz toda a diferença no sol quente.', curtidas:43 },
      { inicial:'N', nome:'Nelson A.', local:'Vitória, ES', estrelas:5, data:'Out 2024', texto:'Levo em toda pescaria. Lavei junto com as roupas várias vezes e continua firme, não deformou. A alça de queixo no vento do barco faz muita diferença.', curtidas:31 },
      { inicial:'O', nome:'Osvaldo R.', local:'João Pessoa, PB', estrelas:5, data:'Set 2024', texto:'Presenteei o meu pai pescador com esse chapéu. Ele ficou tão satisfeito que pediu mais dois pra dar de presente pros amigos. Produto excelente pelo valor.', curtidas:26 },
    ],
    ratingBars: [82, 12, 4, 1, 1],
  },
};

// ─── MODAL DE PRODUTO ─────────────────────────────────────────────────────────

let modalImgAtual = 0;
let modalProdutoAtual = null;

function abrirModal(id) {
  const p = PRODUTOS[id];
  if (!p) return;
  modalProdutoAtual = p;
  modalImgAtual = 0;

  // Categoria e título
  document.getElementById('modal-categoria').textContent = p.categoria;
  document.getElementById('modal-titulo').textContent = p.nome;

  // Social proof
  document.getElementById('modal-social-proof').innerHTML = `
    <span class="stars" style="color:#f5a623;font-size:15px">★★★★★</span>
    <span style="font-size:13px;font-weight:800;color:#eee">${p.rating}</span>
    <span style="font-size:12px;color:#888">(${p.ratingCount})</span>
    <span class="sold-badge" style="margin-left:4px">🔥 ${p.vendidos}</span>
  `;

  // Descrição
  document.getElementById('modal-desc').textContent = p.desc;

  // Specs
  const tbody = document.getElementById('modal-specs-table');
  tbody.innerHTML = p.specs.map(([k,v]) =>
    `<tr><td>${k}</td><td>${v}</td></tr>`
  ).join('');

  // Cores
  const coresEl = document.getElementById('modal-cores');
  coresEl.innerHTML = p.cores.map((c, i) =>
    `<div class="modal-cor-dot ${c.cls} ${i===0?'active':''}" title="${c.nome}" onclick="modalSelectCor(this,${i})"></div>`
  ).join('');

  // Preços
  document.getElementById('modal-preco-de').textContent = p.precoDe;
  document.getElementById('modal-preco-por').textContent = p.precoPor;
  document.getElementById('modal-preco-pix').innerHTML = `💚 ${p.pix}`;
  document.getElementById('modal-parcelamento').textContent = p.parcela;

  // Stock
  document.getElementById('modal-stock-fill').style.width = p.stockPct + '%';
  document.getElementById('modal-stock-label').textContent = p.stockLabel;

  // Botão comprar
  const btn = document.getElementById('modal-btn-comprar');
  btn.textContent = '🛒 COMPRAR AGORA';
  btn.onclick = () => {
    addCart(p.nome, p.precoNum);
    fecharModalBtn();
  };

  // Galeria — lê os srcs já resolvidos do DOM (funciona com path relativo e com base64)
  const cardEl = document.querySelector('[data-produto="' + id + '"]');
  const domImgs = cardEl ? Array.from(cardEl.querySelectorAll('.produto-img')).map(el => el.src) : p.imgs;
  modalProdutoAtual._srcs = domImgs;

  const mainImg = document.getElementById('modal-img-main');
  mainImg.src = domImgs[0] || '';
  mainImg.alt = p.nome;

  // Thumbs
  const thumbsEl = document.getElementById('modal-thumbs');
  thumbsEl.innerHTML = domImgs.map((src, i) =>
    '<img class="modal-thumb ' + (i===0?'active':'') + '" src="' + src + '" alt="' + (p.cores[i] ? p.cores[i].nome : '') + '" onclick="modalSwitchImg(this,' + i + ')" />'
  ).join('');

  // Reviews header
  const [b5,b4,b3,b2,b1] = p.ratingBars;
  document.getElementById('modal-reviews-header').innerHTML = `
    <div class="reviews-score-big">
      <div class="reviews-score-num">${p.rating}</div>
      <div class="reviews-score-stars">★★★★★</div>
      <div class="reviews-score-count">${p.ratingCount}</div>
    </div>
    <div class="reviews-bars">
      ${[[5,b5],[4,b4],[3,b3],[2,b2],[1,b1]].map(([n,pct])=>`
        <div class="review-bar-row">
          <span class="review-bar-label">${n} ★</span>
          <div class="review-bar-bg"><div class="review-bar-fill" style="width:${pct}%"></div></div>
          <span class="review-bar-pct">${pct}%</span>
        </div>
      `).join('')}
    </div>
  `;

  // Reviews list
  document.getElementById('modal-reviews-list').innerHTML = p.reviews.map(r => `
    <div class="review-card">
      <div class="review-card-header">
        <div class="review-avatar">${r.inicial}</div>
        <div class="review-meta">
          <div class="review-name">${r.nome}</div>
          <div class="review-info">${r.local}</div>
          <div class="review-stars-date">
            <span class="review-stars">${'★'.repeat(r.estrelas)}</span>
            <span class="review-date">${r.data}</span>
          </div>
        </div>
        <span class="review-verified">✔ Compra verificada</span>
      </div>
      <div class="review-text">"${r.texto}"</div>
      <div class="review-helpful">👍 <span>${r.curtidas}</span> pessoas acharam útil</div>
    </div>
  `).join('');

  // Abre overlay
  const overlay = document.getElementById('produto-modal-overlay');
  overlay.classList.add('open');
  document.body.style.overflow = 'hidden';
  overlay.scrollTop = 0;
}

function fecharModal(e) {
  if (e.target === document.getElementById('produto-modal-overlay')) {
    fecharModalBtn();
  }
}

function fecharModalBtn() {
  document.getElementById('produto-modal-overlay').classList.remove('open');
  document.body.style.overflow = '';
}

function modalSwitchImg(thumb, idx) {
  modalImgAtual = idx;
  var srcs = modalProdutoAtual._srcs || modalProdutoAtual.imgs;
  document.getElementById('modal-img-main').src = srcs[idx] || '';
  document.querySelectorAll('.modal-thumb').forEach(function(t,i){ t.classList.toggle('active', i===idx); });
  document.querySelectorAll('.modal-cor-dot').forEach(function(d,i){ d.classList.toggle('active', i===idx); });
}

function modalSelectCor(dot, idx) {
  modalImgAtual = idx;
  var srcs = modalProdutoAtual._srcs || modalProdutoAtual.imgs;
  document.getElementById('modal-img-main').src = srcs[idx] || '';
  document.querySelectorAll('.modal-cor-dot').forEach(function(d){ d.classList.remove('active'); });
  dot.classList.add('active');
  document.querySelectorAll('.modal-thumb').forEach(function(t,i){ t.classList.toggle('active', i===idx); });
}

// Fecha modal com ESC
document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') fecharModalBtn();
});

// Impede que cliques DENTRO dos botões dos cards abram o modal involuntariamente
document.addEventListener('DOMContentLoaded', function() {
  document.querySelectorAll('.btn-comprar, .cor-dot, .thumb').forEach(function(el) {
    el.addEventListener('click', function(e) { e.stopPropagation(); });
  });
});

// ─── CURTIR ───────────────────────────────────────────────────────────────────

var curtidosPorProduto = {};

function curtirProduto() {
  var id = modalProdutoAtual ? modalProdutoAtual.id : null;
  if (!id) return;
  if (curtidosPorProduto[id]) return; // já curtiu
  curtidosPorProduto[id] = true;

  var btn = document.getElementById('btn-curtir');
  var num = document.getElementById('curtir-num');
  var icon = btn.querySelector('.curtir-icon');

  var atual = parseInt(num.textContent, 10) || 0;
  num.textContent = atual + 1;
  icon.textContent = '❤️';
  btn.classList.add('curtido');
  btn.disabled = true;
}

// ─── GALERIA DOS CARDS ────────────────────────────────────────────────────────

function switchImg(thumb, idx) {
  const card = thumb.closest('.produto-card');
  card.querySelectorAll('.produto-img').forEach((img, i) => img.classList.toggle('active', i === idx));
  card.querySelectorAll('.thumb').forEach((t, i) => t.classList.toggle('active', i === idx));
  card.querySelectorAll('.cor-dot').forEach((d, i) => d.classList.toggle('active', i === idx));
}

function selectCor(dot, produto, idx) {
  const card = dot.closest('.produto-card');
  card.querySelectorAll('.cor-dot').forEach(d => d.classList.remove('active'));
  dot.classList.add('active');
  card.querySelectorAll('.produto-img').forEach((img, i) => img.classList.toggle('active', i === idx));
  card.querySelectorAll('.thumb').forEach((t, i) => t.classList.toggle('active', i === idx));
}

// ─── CARRINHO ─────────────────────────────────────────────────────────────────

let cart = [];

function addCart(nome, preco) {
  const existing = cart.find(item => item.nome === nome);
  if (existing) {
    existing.qty += 1;
  } else {
    cart.push({ nome, preco, qty: 1 });
  }
  renderCart();
  openCart();
}

function removeCart(idx) {
  cart.splice(idx, 1);
  renderCart();
}

function renderCart() {
  const container = document.getElementById('cart-items');
  const footer = document.getElementById('cart-footer');
  const countEl = document.getElementById('cart-count');
  const totalEl = document.getElementById('cart-total-val');

  const totalQty = cart.reduce((s, i) => s + i.qty, 0);
  countEl.textContent = totalQty;

  if (cart.length === 0) {
    container.innerHTML = '<div class="cart-empty">Seu carrinho está vazio.<br />Adicione produtos para continuar.</div>';
    footer.style.display = 'none';
    return;
  }

  footer.style.display = 'block';
  let total = 0;
  container.innerHTML = cart.map((item, idx) => {
    const sub = item.preco * item.qty;
    total += sub;
    return `
      <div class="cart-item">
        <div class="cart-item-info">
          <div class="cart-item-name">${item.nome}${item.qty > 1 ? ` (×${item.qty})` : ''}</div>
          <div class="cart-item-price">R$${sub.toFixed(2).replace('.', ',')}</div>
        </div>
        <button class="cart-item-remove" onclick="removeCart(${idx})" title="Remover">✕</button>
      </div>
    `;
  }).join('');
  totalEl.textContent = 'R$' + total.toFixed(2).replace('.', ',');
}

function toggleCart() {
  const sidebar = document.getElementById('cart-sidebar');
  const overlay = document.getElementById('cart-overlay');
  const isOpen = sidebar.classList.contains('open');
  sidebar.classList.toggle('open', !isOpen);
  overlay.classList.toggle('open', !isOpen);
  document.body.style.overflow = isOpen ? '' : 'hidden';
}

function openCart() {
  document.getElementById('cart-sidebar').classList.add('open');
  document.getElementById('cart-overlay').classList.add('open');
  document.body.style.overflow = 'hidden';
}

// ─── CHECKOUT / SYNCPAY ───────────────────────────────────────────────────────
// Chave PÚBLICA da SyncPay (identificador do merchant — não é secreta)
const SYNCPAY_PUBLIC_KEY = 'bb0f14ea-c434-4e5e-b249-342da61fee72';

function checkout() {
  if (cart.length === 0) return;

  const total = cart.reduce((s, i) => s + i.preco * i.qty, 0);

  // Monta os produtos no formato que a SyncPay aceita via query string / POST
  // A URL base do checkout da SyncPay — ajuste se a deles for diferente
  const SYNCPAY_CHECKOUT_URL = 'https://syncpay.com.br/checkout/' + SYNCPAY_PUBLIC_KEY;

  // Monta params: nome dos produtos e valor total
  // A SyncPay usa o campo `amount` em centavos (inteiro)
  const params = new URLSearchParams();
  params.set('amount', Math.round(total * 100)); // centavos
  params.set('description', cart.map(i =>
    i.nome + (i.qty > 1 ? ' x' + i.qty : '')
  ).join(', '));

  // Redireciona para o checkout da SyncPay
  // O webhook vai receber o pagamento confirmado e gerar o código de rastreio
  window.location.href = SYNCPAY_CHECKOUT_URL + '?' + params.toString();
}

// ─── UTILIDADES ───────────────────────────────────────────────────────────────

document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const href = a.getAttribute('href');
    if (!href || href === '#') return;
    try { const target = document.querySelector(href); if (target) { e.preventDefault(); target.scrollIntoView({ behavior:'smooth', block:'start' }); } } catch(err) {}
  });
});

const header = document.querySelector('.header');
window.addEventListener('scroll', () => {
  header.style.boxShadow = window.scrollY > 20 ? '0 2px 20px rgba(0,0,0,.5)' : 'none';
}, { passive: true });

renderCart();

// ─── COUNTDOWN TIMER ──────────────────────────────────────────────────────────

(function() {
  var target = new Date();
  target.setDate(target.getDate() + 3);
  target.setHours(23, 59, 59, 0);

  function pad(n) { return n < 10 ? '0' + n : '' + n; }

  function tick() {
    var now = new Date().getTime();
    var diff = target.getTime() - now;
    if (diff < 0) {
      target = new Date(now + 48 * 60 * 60 * 1000);
      diff = target.getTime() - now;
    }
    var h = Math.floor(diff / 3600000);
    var m = Math.floor((diff % 3600000) / 60000);
    var s = Math.floor((diff % 60000) / 1000);
    var elH = document.getElementById('cd-h');
    var elM = document.getElementById('cd-m');
    var elS = document.getElementById('cd-s');
    if (elH) elH.textContent = pad(h);
    if (elM) elM.textContent = pad(m);
    if (elS) elS.textContent = pad(s);
  }

  tick();
  setInterval(tick, 1000);
})();

// ─── SCROLL REVEAL (Intersection Observer) ───────────────────────────────────

(function() {
  var items = document.querySelectorAll('.reveal-up, .reveal-left, .reveal-right');
  if (!items.length) return;

  var observer = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

  items.forEach(function(el) { observer.observe(el); });
})();

/* ============================================================
   SCROLL TO CARD — links de categoria no footer
   ============================================================ */
function scrollToCard(produtoId) {
  var card = document.querySelector('[data-produto="' + produtoId + '"]');
  if (!card) return;
  card.scrollIntoView({ behavior: 'smooth', block: 'center' });
  card.style.outline = '2px solid #e85d04';
  card.style.outlineOffset = '3px';
  setTimeout(function() {
    card.style.outline = '';
    card.style.outlineOffset = '';
  }, 1800);
}

/* ============================================================
   MODAIS DE INFORMAÇÃO
   ============================================================ */
var INFO_CONTENT = {
  privacidade: {
    titulo: 'Política de Privacidade',
    html: '<p>A Causa Solidária respeita sua privacidade e está comprometida em proteger seus dados pessoais de acordo com a Lei Geral de Proteção de Dados (LGPD — Lei 13.709/2018).</p>' +
      '<h4>Dados coletados</h4>' +
      '<ul>' +
      '<li>Nome completo, CPF, e-mail e telefone — para processamento de pedidos.</li>' +
      '<li>Endereço de entrega — para cálculo de frete e despacho.</li>' +
      '<li>Dados de navegação (cookies técnicos) — para funcionamento do site.</li>' +
      '</ul>' +
      '<h4>Como usamos seus dados</h4>' +
      '<ul>' +
      '<li>Processamento e entrega do seu pedido.</li>' +
      '<li>Comunicação sobre status do pedido e rastreio.</li>' +
      '<li>Melhoria da experiência de compra.</li>' +
      '</ul>' +
      '<h4>Compartilhamento</h4>' +
      '<p>Seus dados são compartilhados apenas com parceiros de logística e processadoras de pagamento (Mercado Pago / PagBank), exclusivamente para finalização da compra. Não vendemos dados a terceiros.</p>' +
      '<h4>Seus direitos (LGPD)</h4>' +
      '<ul>' +
      '<li>Acesso, correção e exclusão dos seus dados.</li>' +
      '<li>Revogação de consentimento a qualquer momento.</li>' +
      '<li>Portabilidade dos dados.</li>' +
      '</ul>' +
      '<p>Para exercer seus direitos, entre em contato através das nossas redes sociais ou formulário de contato.</p>'
  },
  termos: {
    titulo: 'Termos de Uso',
    html: '<p>Ao navegar e realizar compras no site Causa Solidária, você concorda com os termos abaixo.</p>' +
      '<h4>Produtos</h4>' +
      '<p>Todos os produtos são importados diretamente de fábricas na China. As fotos são ilustrativas; pequenas variações de cor entre lotes são possíveis. Especificações técnicas são as constantes nas fichas de produto.</p>' +
      '<h4>Preços</h4>' +
      '<p>Os preços são em Reais (BRL) e podem ser alterados sem aviso prévio. O valor cobrado é o exibido no momento da finalização do pedido.</p>' +
      '<h4>Responsabilidades</h4>' +
      '<ul>' +
      '<li>A Causa Solidária não se responsabiliza por uso inadequado dos produtos.</li>' +
      '<li>Prazos de entrega são estimados e sujeitos a variações dos Correios / transportadoras.</li>' +
      '<li>Em caso de extravio, iniciaremos sindicância com a transportadora em até 48h.</li>' +
      '</ul>' +
      '<h4>Propriedade intelectual</h4>' +
      '<p>Todo o conteúdo deste site (textos, imagens, layout) é de propriedade da Causa Solidária e não pode ser reproduzido sem autorização.</p>' +
      '<p>Dúvidas: <strong>contato@causasolidaria.com.br</strong></p>'
  },
  troca: {
    titulo: 'Política de Troca e Devolução',
    html: '<p>Queremos que você fique 100% satisfeito. Nossa política segue o Código de Defesa do Consumidor (Lei 8.078/90).</p>' +
      '<h4>Prazo para troca ou devolução</h4>' +
      '<ul>' +
      '<li><strong>7 dias corridos</strong> a partir do recebimento para devoluções por arrependimento.</li>' +
      '<li><strong>30 dias</strong> para defeito de fabricação — cobrimos total.</li>' +
      '</ul>' +
      '<h4>Condições</h4>' +
      '<ul>' +
      '<li>Produto sem uso, com etiquetas e embalagem original.</li>' +
      '<li>Itens de pesca com sinais de uso aquático não são elegíveis para devolução por arrependimento.</li>' +
      '<li>Frete de devolução por defeito de fabricação é por nossa conta.</li>' +
      '</ul>'
  },
  frete: {
    titulo: 'Frete e Entrega',
    html: '<h4>Frete 100% Grátis</h4>' +
      '<p>Todo e qualquer pedido tem frete grátis para todo o Brasil — sem valor mínimo, sem exceção. Nenhum produto do nosso site cobra frete.</p>' +
      '<h4>Prazos estimados</h4>' +
      '<ul>' +
      '<li><strong>Capitais e regiões metropolitanas:</strong> 15 a 25 dias úteis</li>' +
      '<li><strong>Interior e demais cidades:</strong> 20 a 35 dias úteis</li>' +
      '<li><strong>Norte, Nordeste e regiões remotas:</strong> 30 a 50 dias úteis</li>' +
      '</ul>' +
      '<p>Os prazos são contados a partir da confirmação do pagamento. Para PIX, a confirmação é instantânea. Para cartão de crédito, em até 1 dia útil.</p>' +
      '<h4>Rastreamento</h4>' +
      '<p>Você recebe o código de rastreamento por e-mail assim que o pedido é despachado. O rastreio funciona no site dos Correios ou da transportadora designada.</p>' +
      '<h4>Importação direta</h4>' +
      '<p>Nossos produtos partem diretamente da China. Os prazos acima já consideram o transporte internacional. Todos os produtos passam pela aduana sem custo adicional para você.</p>'
  }
};

function abrirInfoModal(tipo) {
  var content = INFO_CONTENT[tipo];
  if (!content) return;
  document.getElementById('info-modal-content').innerHTML =
    '<h3>' + content.titulo + '</h3>' + content.html;
  var overlay = document.getElementById('info-modal-overlay');
  overlay.classList.add('open');
  document.body.style.overflow = 'hidden';
}

function fecharInfoModal(e) {
  if (e && e.target !== document.getElementById('info-modal-overlay')) return;
  _fecharInfoModal();
}

function fecharInfoModalBtn() {
  _fecharInfoModal();
}

function _fecharInfoModal() {
  var overlay = document.getElementById('info-modal-overlay');
  if (overlay) overlay.classList.remove('open');
  document.body.style.overflow = '';
}

document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') {
    _fecharInfoModal();
  }
});

/* ============================================================
   CARD SLIDES — setas laterais
   ============================================================ */
function csArrow(btn, dir) {
  var wrap = btn.closest('.card-slides');
  if (!wrap) return;
  var idx = parseInt(wrap.dataset.slideIdx || '0');
  var total = wrap.querySelectorAll('.card-slide').length;
  idx = (idx + dir + total) % total;
  _csGoTo(wrap, idx);
}

function _csGoTo(wrap, idx) {
  var slides = wrap.querySelectorAll('.card-slide');
  slides.forEach(function(s) {
    s.style.transform = 'translateX(' + (-idx * 100) + '%)';
  });
  wrap.dataset.slideIdx = idx;
}

// Touch swipe
(function() {
  function _initInteractives() {
    document.querySelectorAll('.card-slides').forEach(function(wrap) {
      var startX = null;
      wrap.addEventListener('touchstart', function(e) { startX = e.touches[0].clientX; }, {passive:true});
      wrap.addEventListener('touchend', function(e) {
        if (startX === null) return;
        var dx = e.changedTouches[0].clientX - startX;
        var idx = parseInt(wrap.dataset.slideIdx || '0');
        var total = wrap.querySelectorAll('.card-slide').length;
        if (dx < -40) idx = Math.min(idx + 1, total - 1);
        else if (dx > 40) idx = Math.max(idx - 1, 0);
        _csGoTo(wrap, idx);
        startX = null;
      }, {passive:true});
    });

    /* ---- Preview bars — hover mostra imagem da cor ---- */
    document.querySelectorAll('.produto-preview-bars').forEach(function(barsEl) {
      var card = barsEl.closest('.produto-card');
      if (!card) return;
      var imgs = Array.from(card.querySelectorAll('.produto-img'));
      var bars = Array.from(barsEl.querySelectorAll('.ppb'));
      bars.forEach(function(bar, i) {
        bar.addEventListener('mouseenter', function(e) {
          e.stopPropagation();
          imgs.forEach(function(img, j) { img.classList.toggle('active', j === i); });
          bars.forEach(function(b, j) { b.classList.toggle('active', j === i); });
        });
      });
      barsEl.addEventListener('mouseleave', function() {
        imgs.forEach(function(img, j) { img.classList.toggle('active', j === 0); });
        bars.forEach(function(b, j) { b.classList.toggle('active', j === 0); });
      });
    });

    /* ---- Abas de categoria ---- */
    var catTabs = document.querySelectorAll('.cat-tab');
    catTabs.forEach(function(tab) {
      tab.addEventListener('click', function() {
        catTabs.forEach(function(t) { t.classList.remove('active'); });
        tab.classList.add('active');
        var cat = tab.dataset.cat;
        var cards = document.querySelectorAll('.produto-card');
        cards.forEach(function(card) {
          if (cat === 'all' || card.dataset.cat === cat) {
            card.style.display = '';
          } else {
            card.style.display = 'none';
          }
        });
      });
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', _initInteractives);
  } else {
    _initInteractives();
  }
})();
