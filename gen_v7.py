#!/usr/bin/env python3
import base64, os

def b64font(path):
    return base64.b64encode(open(path,'rb').read()).decode()

def b64img(path):
    ext = path.rsplit('.',1)[-1].lower()
    mime = 'image/jpeg' if ext in ('jpg','jpeg') else 'image/png'
    data = base64.b64encode(open(path,'rb').read()).decode()
    return f'data:{mime};base64,{data}'

inter_r = b64font('/usr/share/fonts/opentype/inter/Inter-Regular.otf')
inter_b = b64font('/usr/share/fonts/opentype/inter/Inter-Bold.otf')
dejavu  = b64font('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf')

IMG = '/home/claude/causasolidaria/img_opt/'

# Vídeos ficam como arquivos separados no artifact (video/mochila.mp4, etc.)
# O HTML referencia com path relativo para não estourar o limite de 32MB do arquivo HTML.
vid_mochila  = 'video/mochila.mp4'
vid_calca    = 'video/calca.mp4'
vid_bota     = 'video/bota.mp4'
vid_camisa   = 'video/camisa.mp4'
vid_jaqueta  = 'video/jaqueta.mp4'
vid_chapeu   = 'video/chapeu.mp4'
vid_oculos    = 'video/oculos.mp4'
vid_powerbank = 'video/powerbank.mp4'
vid_garrafa   = 'video/garrafa.mp4'
vid_copo      = 'video/copo.mp4'
vid_headlamp  = 'video/headlamp.mp4'
vid_lanterna  = 'video/lanterna.mp4'
vid_pochete   = 'video/pochete.mp4'
vid_barraca   = 'video/barraca.mp4'
vid_rede      = 'video/rede.mp4'
vid_camiseta  = 'video/camiseta.mp4'

PRODUCTS = [
    {
        'id':'mochila','cat':'mochilas','badge':'-60%','hot':True,'sizes':['Único'],
        'name':'Mochila Tática 45L',
        'sub':'Oxford 1000D · Sistema MOLLE',
        'desc':'Mochila militar com sistema MOLLE completo, zíper YKK, divisória para notebook 17", alças acolchoadas e suporte para hidratação. Ideal para uso tático, trilhas e viagens.',
        'old':'R$ 149,90','price':'R$ 59,90','parc':'3× R$ 19,97 sem juros',
        'tags':['MOLLE','YKK','Oxford 1000D','45 Litros'],
        'colors':['#111111','#3d6b1f','#8b7355'],
        'colornames':['Preto','Verde Militar','Caqui'],
        'img1': b64img(IMG+'mochila-preta.jpg'),
        'img2': b64img(IMG+'mochila-verde.jpg'),
        'img3': b64img(IMG+'mochila-caqui.jpg'),
        'sold': 1247,
        'video': vid_mochila,
        'specs': [('Material','Oxford 1000D'),('Volume','45 Litros'),('Zíper','YKK #10'),('Suporte Hidratação','Sim'),('Sistema MOLLE','Completo'),('Garantia','12 meses')],
        'reviews': [
            {'name':'Carlos M.','stars':5,'text':'Qualidade absurda pro preço. Comprei pra trilha e parece que vai durar anos.'},
            {'name':'Rafael S.','stars':5,'text':'Mochila chegou em 8 dias. Material muito resistente, costuras firmes.'},
            {'name':'André L.','stars':4,'text':'Muito boa! Só achei que poderia ter mais divisórias internas.'},
            {'name':'Vinícius T.','stars':5,'text':'Sistema MOLLE completo como descrito. Cabem várias bolsas acessórias.'},
            {'name':'Henrique O.','stars':5,'text':'Terceira mochila que compro aqui. Essa é a melhor de todas.'},
            {'name':'Danilo R.','stars':4,'text':'Boa resistência, zíper YKK de verdade. Demorou 11 dias pra chegar mas valeu.'},
            {'name':'Cleber N.','stars':5,'text':'Usei numa trilha de 3 dias com chuva e não entrou água. Excelente.'},
        ]
    },
    {
        'id':'calca','cat':'roupas','badge':'-55%','hot':False,'sizes':['38','40','42','44','46','48'],
        'name':'Calça Tática Rip-Stop',
        'sub':'Combat Field · Multi-bolso',
        'desc':'Calça tática em tecido Rip-Stop de alta resistência, com 8 bolsos estratégicos, ajuste na cintura e tornozelos, reforço nos joelhos e stretch lateral para maior mobilidade.',
        'old':'R$ 154,90','price':'R$ 69,90','parc':'3× R$ 23,30 sem juros',
        'tags':['Rip-Stop','Cargo','Stretch'],
        'colors':['#111111','#8b7355','#6b7c5e'],
        'colornames':['Preto','Caqui','Verde'],
        'img1': b64img(IMG+'calca-preta.jpg'),
        'img2': b64img(IMG+'calca-caqui.jpg'),
        'img3': b64img(IMG+'calca-verde.jpg'),
        'sold': 389,
        'video': vid_calca,
        'specs': [('Material','Rip-Stop 65/35'),('Bolsos','8 bolsos'),('Cintura','Ajustável'),('Stretch','Lateral 4-way'),('Reforço','Joelhos duplos'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Marcos T.','stars':5,'text':'Calça excelente! Uso no trabalho de campo todo dia e não rasga nada.'},
            {'name':'João P.','stars':4,'text':'Ótima qualidade, o stretch lateral ajuda muito na movimentação.'},
            {'name':'Felipe R.','stars':5,'text':'Comprei 3 unidades. Melhor custo-benefício que já vi nesse segmento.'},
            {'name':'Luciano B.','stars':3,'text':'Boa calça, mas o tamanho veio um pouco grande. Peçam um número abaixo.'},
            {'name':'Eduardo V.','stars':5,'text':'8 bolsos funcionais de verdade. Uso no dia a dia na roça sem problema.'},
        ]
    },
    {
        'id':'bota','cat':'calcados','badge':'-65%','hot':True,'sizes':['38','39','40','41','42','43','44'],
        'name':'Bota Tática Desert 8"',
        'sub':'Couro Nobuck · Sola Vibram',
        'desc':'Bota de couro Nobuck com cano alto de 8 polegadas, palmilha ortopédica removível, sola Vibram antiderrapante e forro respirável. Certificada para uso tático e esportivo.',
        'old':'R$ 169,90','price':'R$ 59,70','parc':'3× R$ 19,90 sem juros',
        'tags':['Nobuck','Vibram','8 pol.'],
        'colors':['#111111','#5c3d1e','#c4a882'],
        'colornames':['Preto','Marrom','Areia'],
        'img1': b64img(IMG+'bota-preta.jpg'),
        'img2': b64img(IMG+'bota-marrom.jpg'),
        'img3': b64img(IMG+'bota-areia.jpg'),
        'sold': 831,
        'video': vid_bota,
        'specs': [('Material','Couro Nobuck'),('Cano','8 polegadas'),('Sola','Vibram Original'),('Palmilha','Ortopédica'),('Forro','Respirável'),('Garantia','12 meses')],
        'reviews': [
            {'name':'Diego F.','stars':5,'text':'Bota incrível. Uso no serviço e nunca tive problema com sola ou costura.'},
            {'name':'Ricardo A.','stars':5,'text':'Excelente conforto para o dia todo. A palmilha ortopédica faz diferença.'},
            {'name':'Bruno M.','stars':4,'text':'Muito resistente e bonita. Demorou 10 dias mas valeu a espera.'},
            {'name':'Welton S.','stars':5,'text':'Já usei bota de R$400 e essa daqui não perde em nada. Surpreendente.'},
            {'name':'Patrick A.','stars':4,'text':'Confortável desde o primeiro dia, sem precisar amaciar. Boa qualidade.'},
            {'name':'Nilton C.','stars':3,'text':'Bota boa mas o cadarço poderia ser mais resistente. O resto é ótimo.'},
        ]
    },
    {
        'id':'camisa','cat':'roupas','badge':'-58%','hot':False,'sizes':['P','M','G','GG','XGG'],
        'name':'Conjunto de Pesca UV50+',
        'sub':'UPF 50+ · Anti-odor · Manga Longa',
        'desc':'Conjunto de pesca com fator de proteção solar UPF50+, tecido respirável de alta performance que mantém a temperatura corporal estável, tecnologia anti-odor e ventilação estratégica nas axilas. Ideal para longas horas sob sol intenso.',
        'old':'R$ 474,90','price':'R$ 199,90','parc':'5× R$ 39,98 sem juros',
        'tags':['UV50+','Anti-odor','Respirável'],
        'colors':['#111111','#8b7355','#3d6b1f'],
        'colornames':['Preto','Caqui','Verde'],
        'img1': b64img(IMG+'pesca-preta.jpg'),
        'img2': b64img(IMG+'pesca-caqui.jpg'),
        'img3': b64img(IMG+'pesca-verde.jpg'),
        'sold': 214,
        'video': vid_camisa,
        'specs': [('Proteção','UPF 50+'),('Tecido','Poliéster Respirável'),('Anti-odor','Sim'),('Ventilação','Axilas e costas'),('Manga','Longa'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Alexandre B.','stars':5,'text':'Ótima para pesca! Uso no barco o dia todo e não sinto calor excessivo.'},
            {'name':'Gustavo N.','stars':5,'text':'Proteção solar de verdade. Testei no sol forte e funcionou muito bem.'},
            {'name':'Renato V.','stars':4,'text':'Tecido de qualidade e seca rápido. Recomendo para quem pesca muito.'},
            {'name':'Fábio C.','stars':5,'text':'Conjunto completo por esse preço é roubada boa. Qualidade de loja especializada.'},
            {'name':'Márcio L.','stars':5,'text':'Pesco toda semana e agora uso esse conjunto. Nunca mais me queimei.'},
            {'name':'Sandro P.','stars':4,'text':'Muito bom. Só achei a manga um pouco comprida pra mim, mas é detalhe.'},
            {'name':'Jefferson R.','stars':5,'text':'Meu irmão comprou primeiro e eu fui atrás. Vale cada centavo.'},
        ]
    },
    {
        'id':'jaqueta','cat':'roupas','badge':'-50%','hot':True,'sizes':['P','M','G','GG','XGG'],
        'name':'Jaqueta Softshell Tática',
        'sub':'Windproof · 3 Camadas',
        'desc':'Jaqueta Softshell tática com membrana impermeável de 3 camadas, resistência ao vento, stretch 4-way para total mobilidade, bolsos com zíper YKK e capuz ajustável destacável.',
        'old':'R$ 139,90','price':'R$ 69,70','parc':'3× R$ 23,23 sem juros',
        'tags':['Windproof','Softshell','4-Way Stretch'],
        'colors':['#111111','#3d6b1f','#806b52'],
        'colornames':['Preto','Verde Militar','Caqui'],
        'img1': b64img(IMG+'jaqueta-preta.jpg'),
        'img2': b64img(IMG+'jaqueta-verde.jpg'),
        'img3': b64img(IMG+'jaqueta-caqui.jpg'),
        'sold': 673,
        'video': vid_jaqueta,
        'specs': [('Material','Softshell 3 Camadas'),('Impermeabilidade','10.000mm'),('Stretch','4-Way'),('Capuz','Destacável'),('Zíper','YKK'),('Garantia','12 meses')],
        'reviews': [
            {'name':'Leonardo C.','stars':5,'text':'Jaqueta fantástica para trabalho externo no inverno. Corta o vento perfeitamente.'},
            {'name':'Paulo S.','stars':5,'text':'Qualidade muito acima do esperado pelo preço. Recomendo sem hesitar.'},
            {'name':'Thiago R.','stars':4,'text':'Minha terceira compra aqui. Produtos sempre chegam como descrito.'},
            {'name':'Rodrigo K.','stars':3,'text':'Jaqueta boa mas o capuz encolheu um pouco na primeira lavagem. Lavar à mão.'},
            {'name':'Gabriel F.','stars':5,'text':'Usei numa viagem de inverno e funcionou melhor que esperava. Recomendo.'},
        ]
    },
    {
        'id':'chapeu','cat':'acessorios','badge':'-62%','hot':False,'sizes':['Único (ajustável)'],
        'name':'Chapéu Tático Aba Larga + Patch Bandeira Brasil',
        'sub':'UV50+ · Ajuste Militar · Brinde Exclusivo',
        'desc':'Chapéu tático com aba de 7cm para proteção solar máxima, fator UPF50+, ajuste rápido militar na parte traseira, ventilação lateral e fita interna anti-suor. Acompanha patch de bandeira do Brasil bordado com velcro — encaixa diretamente no painel frontal do chapéu.',
        'old':'R$ 78,90','price':'R$ 29,90','parc':'2× R$ 14,95 sem juros',
        'tags':['UV50+','Aba 7cm','+ Patch Brinde'],
        'colors':['#111111','#8b7355','#3d6b1f'],
        'colornames':['Preto','Caqui','Verde'],
        'img1': b64img(IMG+'chapeu-preto.jpg'),
        'img2': b64img(IMG+'chapeu-caqui.jpg'),
        'img3': b64img(IMG+'chapeu-verde.jpg'),
        'extra_imgs': [b64img(IMG+'chapeu-patch.jpg')],
        'sold': 457,
        'video': vid_chapeu,
        'specs': [('Proteção','UPF 50+'),('Aba','7 centímetros'),('Ajuste','Clip rápido'),('Fita Interna','Anti-suor'),('Ventilação','Lateral'),('Garantia','3 meses')],
        'reviews': [
            {'name':'Sérgio M.','stars':5,'text':'Uso para pesca e ficou muito bom. A aba protege bem o rosto e o pescoço.'},
            {'name':'Rodrigo A.','stars':4,'text':'Qualidade boa e acabamento caprichado. Chegou em 7 dias.'},
            {'name':'Fábio L.','stars':5,'text':'Excelente! Minha mulher também quis um depois de ver o meu.'},
            {'name':'Odilon S.','stars':4,'text':'Ajuste traseiro firme e a fita anti-suor funciona mesmo. Bom custo-benefício.'},
        ]
    },
    {
        'id':'oculos','cat':'acessorios','badge':'-65%','hot':False,'sizes':['Único'],
        'name':'Óculos Polarizado UV400',
        'sub':'Lente Polarizada · Proteção UV400',
        'desc':'Esqueça o reflexo que cansa a vista. A lente polarizada corta o brilho da água e do asfalto que óculos comum nenhum segura, e a proteção UV400 bloqueia 100% dos raios UVA/UVB. Armação esportiva com hastes emborrachadas que não escorregam no suor. Feito pra quem pesca, dirige e encara o sol de frente o dia inteiro.',
        'old':'R$ 142,90','price':'R$ 49,90','parc':'3× R$ 16,63 sem juros',
        'tags':['Polarizado','UV400','Esportivo'],
        'colors':['#1a1a1a','#6b4526','#565c3f'],
        'colornames':['Preto','Tartaruga','Verde Militar'],
        'img1': b64img(IMG+'oculos-preto.jpg'),
        'img2': b64img(IMG+'oculos-tartaruga.jpg'),
        'img3': b64img(IMG+'oculos-verde.jpg'),
        'sold': 318,
        'video': vid_oculos,
        'specs': [('Lente','Polarizada'),('Proteção','UV400 (100% UVA/UVB)'),('Armação','Policarbonato resistente'),('Hastes','Emborrachadas antiderrapante'),('Uso','Pesca, direção, esporte'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Anderson P.','stars':5,'text':'A polarização é de verdade. Pesco há 20 anos e enxergo o fundo do rio como nunca.'},
            {'name':'Thiago M.','stars':5,'text':'Parei de apertar os olhos dirigindo contra o sol. Melhor compra do mês.'},
            {'name':'Wesley R.','stars':4,'text':'Lente excelente, armação firme. Só vem sem estojo rígido, mas pelo preço tá ótimo.'},
            {'name':'Juliano C.','stars':5,'text':'Testei o teste do celular e é polarizado mesmo. Chegou em 9 dias.'},
            {'name':'Marcelo A.','stars':5,'text':'Comprei o tartaruga, ficou lindo. Material não parece de óculos barato.'},
        ]
    },
    {
        'id':'powerbank','cat':'camping','badge':'-53%','hot':True,'sizes':['Único'],
        'name':'Power Bank Solar 20000mAh',
        'sub':'Painel Solar · 2 USB · À prova d\'água',
        'desc':'Acabou a tomada? O sol resolve. 20000mAh carregam seu celular de 4 a 6 vezes, e o painel solar integrado mantém a carga viva na trilha, na pesca ou no apagão. Carcaça emborrachada à prova d\'água e quedas, mosquetão pra pendurar na mochila e lanterna LED de emergência embutida. Energia que não depende de ninguém.',
        'old':'R$ 148,90','price':'R$ 69,90','parc':'3× R$ 23,30 sem juros',
        'tags':['20000mAh','Solar','2x USB','À prova d\'água'],
        'colors':['#2b2b2d','#4a5038','#e8742a'],
        'colornames':['Preto','Verde Militar','Laranja'],
        'img1': b64img(IMG+'powerbank-preto.jpg'),
        'img2': b64img(IMG+'powerbank-verde.jpg'),
        'img3': b64img(IMG+'powerbank-laranja.jpg'),
        'sold': 912,
        'video': vid_powerbank,
        'specs': [('Capacidade','20000mAh'),('Saídas','2x USB'),('Recarga','Cabo + painel solar'),('Proteção','Resistente a água e quedas'),('Extras','Mosquetão + lanterna LED'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Diego F.','stars':5,'text':'Levei pra um acampamento de 4 dias sem energia e carreguei o celular o tempo todo.'},
            {'name':'Rafael N.','stars':4,'text':'Carrega rápido na tomada. O solar é mais pra emergência, mas quebra o galho.'},
            {'name':'Bruno S.','stars':5,'text':'Caiu no barro, lavei na torneira e continua funcionando. Resistente de verdade.'},
            {'name':'Leandro M.','stars':5,'text':'A lanterna embutida já me salvou duas vezes. Carga dura muito.'},
            {'name':'Gustavo P.','stars':4,'text':'Pesado, mas é porque tem bateria de verdade. Chegou em 10 dias.'},
            {'name':'Everton L.','stars':5,'text':'Melhor que power bank de marca que paguei o triplo. Recomendo demais.'},
        ]
    },
    {
        'id':'garrafa','cat':'camping','badge':'-65%','hot':True,'sizes':['Único'],
        'name':'Garrafa Térmica Inox 750ml',
        'sub':'Parede Dupla · Gela por 24h',
        'desc':'Água gelada do sol a pino até o fim do dia. A parede dupla a vácuo em aço inox 304 segura o frio por 24h e o quente por 12h — sem suar por fora, sem gosto de metal por dentro. Pintura texturizada que não escorrega da mão e alça de aço pra prender onde quiser. A garrafa que aguenta o tranco e ainda mantém sua bebida como você deixou.',
        'old':'R$ 99,90','price':'R$ 34,90','parc':'3× R$ 11,63 sem juros',
        'tags':['Inox 304','750ml','24h Gelado','Sem BPA'],
        'colors':['#b2afac','#2e2e2e','#5a5e45'],
        'colornames':['Inox','Preto','Verde Militar'],
        'img1': b64img(IMG+'garrafa-inox.jpg'),
        'img2': b64img(IMG+'garrafa-preto.jpg'),
        'img3': b64img(IMG+'garrafa-verde.jpg'),
        'sold': 1083,
        'video': vid_garrafa,
        'specs': [('Capacidade','750ml'),('Material','Aço inox 304'),('Isolamento','Parede dupla a vácuo'),('Desempenho','24h frio / 12h quente'),('Tampa','Rosca com alça de aço'),('Livre de BPA','Sim')],
        'reviews': [
            {'name':'Paulo R.','stars':5,'text':'Botei gelo às 7h e às 18h ainda tinha pedra de gelo. Impressionante.'},
            {'name':'Fernando A.','stars':5,'text':'Não sua por fora e não passa gosto. Uso na obra todo dia.'},
            {'name':'Caio M.','stars':4,'text':'Ótima garrafa, boca um pouco larga mas segura bem. Vale cada centavo.'},
            {'name':'Rogério S.','stars':5,'text':'Comprei a verde, acabamento top. Parece garrafa de marca cara.'},
            {'name':'Alex T.','stars':5,'text':'Caiu da moto e nem amassou. Aço grosso de verdade.'},
        ]
    },
    {
        'id':'copo','cat':'camping','badge':'-48%','hot':False,'sizes':['Único'],
        'name':'Copo Térmico Inox 550ml',
        'sub':'Tampa com Trava · Parede Dupla',
        'desc':'Seu café quente até a última gole e sua cerveja gelada até o fim do papo. Parede dupla em aço inox 304 que segura a temperatura por horas, tampa transparente com encaixe firme que evita derramar no carro e acabamento fosco que não marca digital. O tamanho certo pra caber no porta-copos e te acompanhar do trabalho à trilha.',
        'old':'R$ 66,90','price':'R$ 34,90','parc':'3× R$ 11,63 sem juros',
        'tags':['Inox 304','550ml','Tampa com Trava'],
        'colors':['#bdb9b6','#262529','#ddd0bd'],
        'colornames':['Inox','Preto','Areia'],
        'img1': b64img(IMG+'copo-inox.jpg'),
        'img2': b64img(IMG+'copo-preto.jpg'),
        'img3': b64img(IMG+'copo-bege.jpg'),
        'sold': 276,
        'video': vid_copo,
        'specs': [('Capacidade','550ml'),('Material','Aço inox 304'),('Tampa','Transparente com encaixe'),('Isolamento','Parede dupla'),('Acabamento','Fosco antidigital'),('Livre de BPA','Sim')],
        'reviews': [
            {'name':'Vitor H.','stars':5,'text':'Café das 8h ainda estava quente às 11h. Virou meu companheiro de home office.'},
            {'name':'Daniel P.','stars':4,'text':'Bom copo, a tampa encaixa firme. Não vaza se deitar na mochila.'},
            {'name':'Renan S.','stars':5,'text':'Comprei o areia, cor linda. Gela refrigerante por horas.'},
            {'name':'Igor M.','stars':5,'text':'Tamanho perfeito pro porta-copo do carro. Melhor que meu antigo de marca.'},
        ]
    },
    {
        'id':'headlamp','cat':'camping','badge':'-57%','hot':True,'sizes':['Único'],
        'name':'Lanterna de Cabeça LED',
        'sub':'Recarregável USB · À prova d\'água',
        'desc':'Mãos livres pra trabalhar, pescar ou montar a barraca no escuro. LED potente com facho que alcança longe e um modo de proximidade pra não cegar quem está do lado. Recarregável por USB — chega de ficar trocando pilha — resistente a respingos e chuva, com strap ajustável que não aperta a cabeça. A luz que vai exatamente pra onde você olha.',
        'old':'R$ 92,90','price':'R$ 39,90','parc':'3× R$ 13,30 sem juros',
        'tags':['LED','Recarregável USB','À prova d\'água'],
        'colors':['#2b2b2c','#565c45','#e8742a'],
        'colornames':['Preto','Verde Militar','Laranja'],
        'img1': b64img(IMG+'headlamp-preto.jpg'),
        'img2': b64img(IMG+'headlamp-verde.jpg'),
        'img3': b64img(IMG+'headlamp-laranja.jpg'),
        'sold': 748,
        'video': vid_headlamp,
        'specs': [('Fonte','LED alto brilho + luz de proximidade'),('Recarga','USB recarregável'),('Resistência','À prova de respingos'),('Modos','Facho / proximidade / piscante'),('Strap','Ajustável elástico'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Márcio L.','stars':5,'text':'Uso na pescaria noturna. Ilumina longe e a bateria dura a noite toda.'},
            {'name':'Sidnei R.','stars':5,'text':'Não precisa mais de pilha, carrega no USB. Facho forte de verdade.'},
            {'name':'Cristiano A.','stars':4,'text':'Boa lanterna, leve na cabeça. O modo piscante ajuda em emergência.'},
            {'name':'Wellington S.','stars':5,'text':'Peguei chuva na trilha e continuou acesa. Resistente como prometido.'},
            {'name':'Jefferson M.','stars':4,'text':'Ótimo custo-benefício. Comprei duas, uma pra mim e uma pro filho.'},
        ]
    },
    {
        'id':'lanterna','cat':'camping','badge':'-63%','hot':False,'sizes':['Único'],
        'name':'Lanterna Tática LED',
        'sub':'Alumínio Aeronáutico · Recarregável',
        'desc':'Luz que intimida a escuridão. LED de alta potência com facho concentrado e longo alcance, corpo em alumínio aeronáutico anodizado que aguenta queda e chuva. Recarregável por USB, com clip de bolso e pegada antiderrapante. Compacta o bastante pra andar no bolso, forte o bastante pra iluminar o quintal inteiro. Ferramenta de verdade, não lembrancinha.',
        'old':'R$ 79,90','price':'R$ 29,90','parc':'3× R$ 9,97 sem juros',
        'tags':['LED','Alumínio','Recarregável USB'],
        'colors':['#2b2b2b','#b0aeac','#565c45'],
        'colornames':['Preto','Inox','Verde Militar'],
        'img1': b64img(IMG+'lanterna-preto.jpg'),
        'img2': b64img(IMG+'lanterna-inox.jpg'),
        'img3': b64img(IMG+'lanterna-verde.jpg'),
        'sold': 193,
        'video': vid_lanterna,
        'specs': [('Fonte','LED alta potência'),('Corpo','Alumínio aeronáutico anodizado'),('Recarga','USB recarregável'),('Extras','Clip de bolso + pegada antiderrapante'),('Resistência','Quedas e respingos'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Adriano P.','stars':5,'text':'Facho muito forte pro tamanho. Ilumino o fundo do sítio inteiro.'},
            {'name':'Nelson R.','stars':4,'text':'Corpo de alumínio pesado na medida. Passa segurança na mão.'},
            {'name':'Robson M.','stars':5,'text':'Caiu no chão de concreto e nem marcou. Lanterna pra vida toda.'},
            {'name':'Emerson S.','stars':5,'text':'Recarrega rápido no USB. Deixo no carro pra emergência.'},
        ]
    },
    {
        'id':'pochete','cat':'acessorios','badge':'-59%','hot':False,'sizes':['Único'],
        'name':'Pochete Transversal Ripstop',
        'sub':'Nylon Ripstop · Alça Ajustável',
        'desc':'A bolsa que resolve a vida sem pesar no corpo. Nylon ripstop resistente à água que aguenta o dia a dia e a chuva rápida, zíper com cursor emborrachado que não trava, e alça com engate rápido que ajusta do peito à cintura em segundos. Espaço certo pra celular, carteira, chaves e power bank — o essencial organizado e colado em você.',
        'old':'R$ 96,90','price':'R$ 39,90','parc':'3× R$ 13,30 sem juros',
        'tags':['Ripstop','Engate Rápido','Resistente à água'],
        'colors':['#2b2b2b','#565c3f','#a8a8aa'],
        'colornames':['Preto','Verde Militar','Cinza'],
        'img1': b64img(IMG+'pochete-preto.jpg'),
        'img2': b64img(IMG+'pochete-verde.jpg'),
        'img3': b64img(IMG+'pochete-cinza.jpg'),
        'sold': 341,
        'video': vid_pochete,
        'specs': [('Material','Nylon ripstop'),('Fechamento','Zíper com cursor emborrachado'),('Alça','Ajustável com engate rápido'),('Resistência','Repelente à água'),('Uso','Transversal peito/cintura'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Tiago R.','stars':5,'text':'Cabe celular grande, carteira e chaves sem estufar. Uso todo dia.'},
            {'name':'Michel A.','stars':4,'text':'Material bom e resistente. A alça ajusta bem pra usar no peito.'},
            {'name':'Douglas S.','stars':5,'text':'Peguei chuva na moto e não molhou nada dentro. Recomendo.'},
            {'name':'Fabrício L.','stars':5,'text':'Comprei a verde, acabamento muito bom pelo preço. Zíper firme.'},
        ]
    },
    {
        'id':'barraca','cat':'camping','badge':'-64%','hot':True,'sizes':['Único'],
        'name':'Barraca Camping 2-3 Pessoas',
        'sub':'Dupla Camada · Impermeável',
        'desc':'Durma seco mesmo quando o tempo vira. Dupla camada com sobreteto impermeável e caimento que escorre a água pra fora, piso reforçado que isola a umidade do chão e tela mosquiteiro que deixa o ar entrar e o mosquito do lado de fora. Monta em minutos com varetas de fibra flexíveis e vai na mochila sem ocupar o mundo. Abrigo de verdade pra 2 ou 3 pessoas.',
        'old':'R$ 419,90','price':'R$ 149,90','parc':'3× R$ 49,97 sem juros',
        'tags':['Dupla Camada','Impermeável','Mosquiteiro'],
        'colors':['#6b7544','#6a6a69'],
        'colornames':['Verde Militar','Cinza'],
        'img1': b64img(IMG+'barraca-verde.jpg'),
        'img2': b64img(IMG+'barraca-cinza.jpg'),
        'sold': 562,
        'video': vid_barraca,
        'specs': [('Capacidade','2 a 3 pessoas'),('Estrutura','Dupla camada com sobreteto'),('Impermeabilidade','Coluna d\'água no sobreteto'),('Piso','Reforçado antiumidade'),('Ventilação','Tela mosquiteiro'),('Varetas','Fibra de vidro flexível')],
        'reviews': [
            {'name':'Ricardo M.','stars':5,'text':'Peguei temporal na serra e não entrou uma gota. Montei em 10 minutos.'},
            {'name':'Sandro P.','stars':4,'text':'Boa barraca, cabe 2 adultos confortável. Com 3 fica justo mas dá.'},
            {'name':'Valter S.','stars':5,'text':'Material do sobreteto é grosso de verdade. Mosquiteiro ajuda muito no calor.'},
            {'name':'Juarez A.','stars':5,'text':'Melhor custo-benefício que achei. Já usei 4 vezes e tá nova.'},
            {'name':'Cláudio R.','stars':4,'text':'Veio tudo certo, varetas firmes. Só o saco de transporte é meio apertado.'},
        ]
    },
    {
        'id':'rede','cat':'camping','badge':'-56%','hot':False,'sizes':['Único'],
        'name':'Rede de Dormir Paraquedas',
        'sub':'Nylon Ripstop · Suporta 200kg',
        'desc':'Seu descanso pendurado onde você quiser. Nylon de paraquedas leve que dobra do tamanho de uma fruta e aguenta até 200kg sem reclamar. Costura dupla reforçada nas pontas, acompanha as fitas e mosquetões pra armar entre duas árvores em menos de um minuto. Da varanda de casa à beira do rio — leva na mochila e esquece que está ali até a hora de deitar.',
        'old':'R$ 112,90','price':'R$ 49,90','parc':'3× R$ 16,63 sem juros',
        'tags':['Nylon Paraquedas','Até 200kg','Ultraleve'],
        'colors':['#565c3f'],
        'colornames':['Verde Militar'],
        'img1': b64img(IMG+'rede-verde.jpg'),
        'extra_imgs': [b64img(IMG+'rede-fechada.jpg')],
        'sold': 428,
        'video': vid_rede,
        'specs': [('Material','Nylon paraquedas ripstop'),('Capacidade','Até 200kg'),('Costura','Dupla reforçada'),('Acompanha','Fitas + mosquetões'),('Peso','Ultraleve, dobra compacto'),('Garantia','6 meses')],
        'reviews': [
            {'name':'Osmar P.','stars':5,'text':'Dobra do nada e aguenta meu peso (105kg) numa boa. Durmo melhor que em cama.'},
            {'name':'Jair M.','stars':5,'text':'Armei entre duas árvores em 1 minuto com os mosquetões que vêm junto.'},
            {'name':'Nilton S.','stars':4,'text':'Tecido fino mas resistente. Ótima pra pescaria de fim de semana.'},
            {'name':'Reinaldo A.','stars':5,'text':'Levo sempre na mochila, não pesa nada. Melhor compra pro sítio.'},
        ]
    },
    {
        'id':'camiseta','cat':'roupas','badge':'-61%','hot':False,'sizes':['P','M','G','GG','XGG'],
        'name':'Camiseta Dry-Fit Camuflada',
        'sub':'Tecido Dry · Secagem Rápida',
        'desc':'A camiseta que não gruda no corpo quando o sol aperta. Tecido dry com microfuros que puxam o suor pra fora e secam num piscar, estampa camuflada sublimada que não desbota na lavagem e corte que veste bem sem apertar. Leve pra pescar, treinar, trabalhar no campo ou só encarar o calor — frescor que dura o dia inteiro.',
        'old':'R$ 89,90','price':'R$ 34,90','parc':'3× R$ 11,63 sem juros',
        'tags':['Dry-Fit','Secagem Rápida','Camuflada'],
        'colors':['#5c5f44','#a08860','#7a7c78'],
        'colornames':['Camuflado Verde','Camuflado Areia','Camuflado Urbano'],
        'img1': b64img(IMG+'camiseta-woodland.jpg'),
        'img2': b64img(IMG+'camiseta-desert.jpg'),
        'img3': b64img(IMG+'camiseta-urban.jpg'),
        'sold': 537,
        'video': vid_camiseta,
        'specs': [('Tecido','Dry-fit poliéster'),('Tecnologia','Microfuros que puxam o suor'),('Secagem','Rápida'),('Estampa','Sublimada antidesbotamento'),('Corte','Regular confortável'),('Garantia','3 meses')],
        'reviews': [
            {'name':'Elton R.','stars':5,'text':'Seca rápido mesmo suando muito. Uso pra pescar o dia todo e fica fresquinha.'},
            {'name':'Maicon A.','stars':4,'text':'Tecido leve e bom. A estampa camuflada é bonita e não desbotou na lavagem.'},
            {'name':'Jonas S.','stars':5,'text':'Comprei a areia e a verde. Caimento ótimo, não gruda no corpo.'},
            {'name':'Severino M.','stars':5,'text':'Uso no trabalho na roça. Não esquenta como camiseta de algodão.'},
            {'name':'Wagner L.','stars':4,'text':'Boa camiseta pelo preço. Peguei o G e serviu certinho.'},
        ]
    },
]

def stars_html(n):
    return ''.join(['<span class="star filled">★</span>' if i < n else '<span class="star">★</span>' for i in range(5)])

def card(p):
    tags = ''.join(f'<span class="tag">{t}</span>' for t in p['tags'])
    # nº de imagens = nº de cores (suporta 1, 2 ou 3)
    imgs_src = [p[f'img{i+1}'] for i in range(len(p['colornames']))]
    imgs_html = ''
    for i, (src, cn) in enumerate(zip(imgs_src, p['colornames'])):
        hidden = ' card-img-hidden' if i > 0 else ''
        imgs_html += f'<img class="card-img{hidden}" src="{src}" alt="{p["name"]} {cn}"/>\n        '
    # swatches do card são apenas exibição (troca de cor só no modal)
    swatches = ''.join(
        f'<span class="swatch swatch-static" style="background:{c}" title="{n}"></span>'
        for c,n in zip(p['colors'],p['colornames'])
    )
    hot_badge = '<span class="badge-hot">🔥 MAIS VENDIDO</span>' if p['hot'] else ''
    avg = sum(r['stars'] for r in p['reviews']) / len(p['reviews'])
    avg_int = int(round(avg))
    # vídeo hover — opcional; só produtos com 'video'. src vazio; JS injeta no 1º mouseenter
    has_video = bool(p.get('video'))
    video_html = (f'<video class="card-video" id="vid-{p["id"]}" data-src="{p["video"]}" loop muted playsinline preload="none" tabindex="-1" aria-hidden="true"></video>') if has_video else ''
    video_handlers = (f' onmouseenter="cardVideoPlay(\'{p["id"]}\')" onmouseleave="cardVideoPause(\'{p["id"]}\')"') if has_video else ''
    return f'''    <div class="card" id="card-{p['id']}" data-cat="{p['cat']}" onclick="openModal('{p['id']}')" tabindex="0" role="button" aria-label="Ver detalhes de {p['name']}"{video_handlers}>
      <div class="card-img-wrap">
        <span class="badge-pct">{p['badge']}</span>
        {hot_badge}
        <span class="badge-stock">⚡ Últimas unidades</span>
        {imgs_html}
        {video_html}
      </div>
      <div class="card-body">
        <div class="card-tags">{tags}</div>
        <h3 class="card-name">{p['name']}</h3>
        <p class="card-sub">{p['sub']}</p>
        <div class="card-rating-row">{stars_html(avg_int)} <span class="rating-count">({len(p['reviews'])} avaliações)</span></div>
        <div class="card-colors"><span class="card-colors-label">Cores disponíveis</span><span class="card-colors-dots">{swatches}</span></div>
        <div class="card-preco">
          <span class="preco-de">{p['old']}</span>
          <span class="preco-por">{p['price']}</span>
        </div>
        <span class="preco-parc">{p['parc']}</span>
        <div class="card-spacer"></div>
        <button class="btn-buy" onclick="event.stopPropagation();openModal('{p['id']}')">Ver Produto →</button>
      </div>
    </div>'''

def modal(p):
    tags = ''.join(f'<span class="tag">{t}</span>' for t in p['tags'])
    # nº de imagens = nº de cores (suporta 1, 2 ou 3)
    imgs_list = [p[f'img{i+1}'] for i in range(len(p['colornames']))]
    swatches = ''.join(
        f'<span class="swatch lg{" swatch-active" if i==0 else ""}" style="background:{c}" title="{n}" data-colorname="{n}" data-img="{imgs_list[i]}" data-modal="{p["id"]}" onclick="modalSwatch(this)" tabindex="0"></span>'
        for i,(c,n) in enumerate(zip(p['colors'],p['colornames']))
    )
    # thumbs = fotos das cores + fotos extras (ângulos sem swatch, ex: rede fechada)
    thumbs_all = imgs_list + list(p.get('extra_imgs', []))
    thumbs_html = ''.join(
        f'<img class="modal-thumb{" active" if i==0 else ""}" src="{src}" onmouseenter="showModalPhoto(\'{p["id"]}\',this.src,this)" onclick="showModalPhoto(\'{p["id"]}\',this.src,this)" alt="foto {i+1}"/>'
        for i,src in enumerate(thumbs_all)
    )
    specs_html = ''.join(f'<tr><td class="spec-k">{k}</td><td class="spec-v">{v}</td></tr>' for k,v in p['specs'])
    reviews_html = ''.join(f'''<div class="review">
      <div class="review-top"><span class="review-name">{r['name']}</span><span class="review-stars">{stars_html(r['stars'])}</span></div>
      <p class="review-text">{r['text']}</p>
    </div>''' for r in p['reviews'])
    avg = sum(r['stars'] for r in p['reviews']) / len(p['reviews'])
    avg_int = int(round(avg))
    return f'''  <div class="modal" id="modal-{p['id']}" role="dialog" aria-modal="true" aria-label="{p['name']}">
    <div class="modal-backdrop" onclick="closeModal()"></div>
    <div class="modal-box">
      <button class="modal-close" onclick="closeModal()" aria-label="Fechar">✕</button>
      <div class="modal-layout">
        <div class="modal-imgs">
          <div class="modal-media" id="mmedia-{p['id']}">
            <img class="modal-img" id="mimg-{p['id']}" src="{p['img1']}" alt="{p['name']}"/>
            {(f'<video class="modal-media-video" id="mvid-{p["id"]}" data-src="{p["video"]}" loop muted playsinline preload="none" tabindex="-1" aria-hidden="true"></video>') if p.get('video') else ''}
          </div>
          <div class="modal-thumbs">
            {thumbs_html}
            {(f'<button class="modal-thumb modal-thumb-video" onmouseenter="showModalVideo(&#39;{p["id"]}&#39;,this)" onclick="showModalVideo(&#39;{p["id"]}&#39;,this)" aria-label="Ver vídeo do produto" title="Vídeo do produto"><img class="modal-thumb-video-bg" id="mtvbg-{p["id"]}" src="{p["img1"]}" alt=""/><span class="modal-thumb-play">▶</span></button>') if p.get('video') else ''}
          </div>
        </div>
        <div class="modal-info">
          <div class="modal-tags">{tags}</div>
          <h2 class="modal-name">{p['name']}</h2>
          <p class="modal-sub">{p['sub']}</p>
          <div class="modal-rating">{stars_html(avg_int)} <span class="rating-count">{len(p['reviews'])} avaliações</span></div>
          <div class="modal-sold">🔥 <strong>{format(p['sold'], ',').replace(',', '.')}</strong> pessoas já compraram</div>
          <p class="modal-desc">{p['desc']}</p>
          <div class="modal-colors-label">Cor: <span class="modal-colors">{swatches}</span></div>
          <div class="modal-sizes-wrap">
            <span class="modal-sizes-label">Tamanho:</span>
            <div class="modal-sizes" id="sizes-{p['id']}">{(f'<span class="size-btn size-active size-single">{p["sizes"][0]}</span>') if len(p['sizes'])==1 else ''.join(f'<button class="size-btn{" size-active" if i==0 else ""}" onclick="selectSize(this)">{s}</button>' for i,s in enumerate(p['sizes']))}</div>
          </div>
          <div class="modal-preco-wrap">
            <span class="preco-de">{p['old']}</span>
            <span class="preco-por">{p['price']}</span>
          </div>
          <span class="preco-parc">{p['parc']}</span>
          <button class="btn-buy full" id="btn-add-{p['id']}" onclick="addToCart('{p['id']}')">🛒 Adicionar ao Carrinho</button>
          <div class="modal-trust">
            <span>🔒 Pagamento seguro</span>
            <span>🚚 Frete grátis Brasil</span>
            <span>↩️ 30 dias devolução</span>
          </div>
          <details class="modal-specs-wrap">
            <summary>Especificações técnicas</summary>
            <table class="specs-table">{specs_html}</table>
          </details>
          <div class="modal-reviews">
            <h3 class="reviews-title">Avaliações de clientes</h3>
            {reviews_html}
          </div>
        </div>
      </div>
    </div>
  </div>'''

cards_html = '\n'.join(card(p) for p in PRODUCTS)
modals_html = '\n'.join(modal(p) for p in PRODUCTS)

def product_js_entry(p):
    names_js = '[' + ','.join(f'"{n}"' for n in p['colornames']) + ']'
    sizes_js = '[' + ','.join(f'"{s}"' for s in p['sizes']) + ']'
    imgs_js  = '[' + ','.join(f'"{p[f"img{i+1}"]}"' for i in range(len(p['colornames']))) + ']'
    return (f'"{p["id"]}":{{name:{json.dumps(p["name"],ensure_ascii=False)},'
            f'price:{json.dumps(p["price"],ensure_ascii=False)},'
            f'colornames:{names_js},sizes:{sizes_js},imgs:{imgs_js}}}')

import json
modal_js_data = '{' + ','.join(product_js_entry(p) for p in PRODUCTS) + '}'

CSS = f"""
@font-face{{font-family:'Inter';font-weight:400;src:url('data:font/otf;base64,{inter_r}') format('opentype');}}
@font-face{{font-family:'Inter';font-weight:700;src:url('data:font/otf;base64,{inter_b}') format('opentype');}}
@font-face{{font-family:'Barlow';font-weight:800;src:url('data:font/ttf;base64,{dejavu}') format('truetype');}}

*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0;}}
html{{font-size:16px;scroll-behavior:smooth;}}
body{{font-family:'Inter',sans-serif;background:#f5f5f5;color:#111;min-height:100vh;}}

/* TOPBAR */
.topbar{{background:#fff;border-bottom:2px solid #1a6b1f;padding:0 24px;position:sticky;top:0;z-index:200;box-shadow:0 2px 8px rgba(0,0,0,.08);}}
.topbar-inner{{max-width:1240px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;height:60px;gap:16px;}}
.logo{{font-family:'Barlow',sans-serif;font-size:20px;font-weight:800;letter-spacing:.05em;color:#111;text-transform:uppercase;line-height:1;}}
.logo em{{color:#1a6b1f;font-style:normal;}}
.logo small{{display:block;font-family:'Inter',sans-serif;font-size:9px;font-weight:400;letter-spacing:.12em;color:#888;text-transform:uppercase;margin-top:1px;}}
.topbar-nav{{display:flex;gap:20px;}}
.topbar-nav a{{font-size:11px;color:#555;text-decoration:none;letter-spacing:.06em;text-transform:uppercase;transition:color .15s;}}
.topbar-nav a:hover{{color:#1a6b1f;}}
.topbar-right{{font-size:11px;color:#777;text-align:right;line-height:1.6;white-space:nowrap;}}

/* ANNOUNCEMENT BAR */
.annbar{{background:#1a6b1f;padding:7px 24px;text-align:center;font-size:12px;font-weight:700;letter-spacing:.07em;color:#fff;text-transform:uppercase;}}
.annbar a{{color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.4);}}

/* OFFER TICKER */
.offer-ticker{{background:#111;overflow:hidden;padding:0;border-bottom:2px solid #1a6b1f;}}
.offer-ticker-inner{{display:flex;animation:tickerScroll 18s linear infinite;white-space:nowrap;width:max-content;}}
.offer-ticker:hover .offer-ticker-inner{{animation-play-state:paused;}}
.offer-tick-item{{display:inline-flex;align-items:center;gap:10px;padding:9px 32px;font-size:12px;font-weight:700;letter-spacing:.08em;color:#fff;text-transform:uppercase;}}
.offer-tick-item .sep{{color:#1a6b1f;font-size:16px;}}
@keyframes tickerScroll{{from{{transform:translateX(0);}}to{{transform:translateX(-50%);}}}}

/* STOCK BANNER */
.stock-banner{{background:#111;border-top:3px solid #1a6b1f;border-bottom:3px solid #1a6b1f;padding:14px 24px;text-align:center;position:relative;overflow:hidden;}}
.stock-banner::before{{content:'';position:absolute;inset:0;background:repeating-linear-gradient(45deg,transparent,transparent 10px,rgba(26,107,31,.06) 10px,rgba(26,107,31,.06) 20px);}}
.stock-banner-inner{{position:relative;display:flex;align-items:center;justify-content:center;gap:20px;flex-wrap:wrap;}}
.stock-badge{{display:inline-flex;align-items:center;gap:8px;background:#1a6b1f;color:#fff;font-family:'Barlow',sans-serif;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:7px 16px;animation:pulse 2s ease-in-out infinite;}}
@keyframes pulse{{0%,100%{{transform:scale(1);box-shadow:0 0 0 0 rgba(26,107,31,.5);}}50%{{transform:scale(1.03);box-shadow:0 0 0 8px rgba(26,107,31,0);}}}}
.stock-text{{font-family:'Barlow',sans-serif;font-size:18px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:#fff;}}
.stock-text em{{color:#4ade80;font-style:normal;}}
.stock-sub{{font-size:11px;color:#aaa;letter-spacing:.08em;text-transform:uppercase;}}

/* MEGA BANNER ANIMADO */
.promo-wrap{{max-width:1200px;margin:0 auto;padding:28px 24px 0;}}
.promo-banner{{position:relative;overflow:hidden;border-radius:14px;border:1px solid rgba(74,222,128,.3);box-shadow:0 18px 50px rgba(0,0,0,.28);}}
.promo-bg{{position:absolute;inset:0;background:linear-gradient(120deg,#0a0f0a 0%,#13351a 25%,#1a6b1f 50%,#13351a 75%,#0a0f0a 100%);background-size:300% 300%;animation:promoGradient 9s ease infinite;}}
@keyframes promoGradient{{0%{{background-position:0% 50%;}}50%{{background-position:100% 50%;}}100%{{background-position:0% 50%;}}}}
.promo-rays{{position:absolute;inset:-50%;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(74,222,128,.06) 0deg,rgba(74,222,128,0) 12deg,rgba(74,222,128,.06) 24deg);animation:promoSpin 26s linear infinite;pointer-events:none;}}
@keyframes promoSpin{{to{{transform:rotate(360deg);}}}}
.promo-shine{{position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.18),transparent);transform:skewX(-18deg);animation:promoShine 4.5s ease-in-out infinite;pointer-events:none;}}
@keyframes promoShine{{0%{{left:-60%;}}45%,100%{{left:140%;}}}}
.promo-content{{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:28px;flex-wrap:wrap;padding:26px 34px;}}
.promo-left{{min-width:240px;}}
.promo-flash{{display:inline-block;background:#facc15;color:#111;font-family:'Barlow',sans-serif;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:4px 12px;border-radius:99px;animation:promoFlash 1.4s ease-in-out infinite;}}
@keyframes promoFlash{{0%,100%{{transform:scale(1);box-shadow:0 0 0 0 rgba(250,204,21,.6);}}50%{{transform:scale(1.05);box-shadow:0 0 0 7px rgba(250,204,21,0);}}}}
.promo-title{{font-family:'Barlow',sans-serif;font-size:clamp(34px,6vw,58px);font-weight:800;line-height:.95;text-transform:uppercase;letter-spacing:.02em;color:#fff;margin:10px 0 6px;text-shadow:0 2px 20px rgba(0,0,0,.4);}}
.promo-title span{{color:#4ade80;}}
.promo-sub{{font-size:14px;color:#dfe9df;letter-spacing:.02em;}}
.promo-sub strong{{color:#facc15;font-size:17px;font-weight:800;}}
.promo-right{{display:flex;flex-direction:column;align-items:center;gap:12px;}}
.promo-cd-label{{font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#9fd9a6;}}
.promo-timer{{display:flex;align-items:center;gap:8px;}}
.cd-box{{display:flex;flex-direction:column;align-items:center;background:rgba(0,0,0,.45);border:1px solid rgba(74,222,128,.35);border-radius:8px;padding:8px 12px;min-width:58px;backdrop-filter:blur(3px);}}
.cd-box span{{font-family:'Barlow',sans-serif;font-size:30px;font-weight:800;color:#fff;line-height:1;font-variant-numeric:tabular-nums;}}
.cd-box small{{font-size:9px;letter-spacing:.1em;text-transform:uppercase;color:#9fd9a6;margin-top:3px;}}
.cd-colon{{font-family:'Barlow',sans-serif;font-size:26px;font-weight:800;color:#4ade80;animation:cdBlink 1s step-end infinite;}}
@keyframes cdBlink{{50%{{opacity:.25;}}}}
.promo-cta{{background:#facc15;color:#111;font-family:'Barlow',sans-serif;font-size:14px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:13px 28px;border:none;border-radius:8px;cursor:pointer;transition:transform .15s,box-shadow .15s;box-shadow:0 6px 20px rgba(250,204,21,.35);}}
.promo-cta:hover{{transform:translateY(-2px);box-shadow:0 10px 28px rgba(250,204,21,.5);}}
@media(max-width:720px){{.promo-content{{flex-direction:column;text-align:center;padding:24px 20px;}}.promo-right{{width:100%;}}}}

/* KIT COMBO BANNER (topo) */
.kit-bar{{position:relative;overflow:hidden;background:linear-gradient(90deg,#0d130d 0%,#163d1d 50%,#0d130d 100%);border-top:1px solid rgba(74,222,128,.22);border-bottom:1px solid rgba(74,222,128,.22);}}
.kit-bar::after{{content:"";position:absolute;top:0;left:-50%;width:35%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.12),transparent);transform:skewX(-18deg);animation:kitShine 5.5s ease-in-out infinite;pointer-events:none;}}
@keyframes kitShine{{0%{{left:-50%;}}55%,100%{{left:150%;}}}}
.kit-bar-inner{{max-width:1200px;margin:0 auto;padding:11px 24px;display:flex;align-items:center;justify-content:space-between;gap:18px 26px;flex-wrap:wrap;position:relative;z-index:2;}}
.kit-bar-left{{display:flex;align-items:center;gap:16px;flex-wrap:wrap;}}
.kit-bar-tag{{display:inline-block;background:#facc15;color:#111;font-family:'Barlow',sans-serif;font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:4px 11px;border-radius:99px;white-space:nowrap;animation:kitPulse 1.8s ease-in-out infinite;}}
@keyframes kitPulse{{0%,100%{{box-shadow:0 0 0 0 rgba(250,204,21,.55);}}50%{{box-shadow:0 0 0 6px rgba(250,204,21,0);}}}}
.kit-bar-combo{{display:flex;align-items:center;gap:8px;flex-wrap:wrap;}}
.kit-chip{{font-family:'Barlow',sans-serif;font-size:13px;font-weight:700;letter-spacing:.02em;color:#fff;white-space:nowrap;}}
.kit-op{{color:#4ade80;font-weight:800;font-size:15px;}}
.kit-bar-right{{display:flex;align-items:center;gap:18px;flex-wrap:wrap;}}
.kit-prices{{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;}}
.kit-sep-price{{font-size:12px;color:#9aa89a;text-decoration:line-through;white-space:nowrap;}}
.kit-kit-price{{font-family:'Barlow',sans-serif;font-size:20px;font-weight:800;color:#facc15;letter-spacing:.02em;white-space:nowrap;}}
.kit-save{{font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#4ade80;background:rgba(74,222,128,.12);border:1px solid rgba(74,222,128,.3);padding:3px 9px;border-radius:99px;white-space:nowrap;}}
.kit-btn{{background:#facc15;color:#111;font-family:'Barlow',sans-serif;font-size:13px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;padding:9px 20px;border:none;border-radius:7px;cursor:pointer;white-space:nowrap;transition:transform .15s,box-shadow .15s;box-shadow:0 4px 14px rgba(250,204,21,.3);}}
.kit-btn:hover{{transform:translateY(-1px);box-shadow:0 7px 20px rgba(250,204,21,.45);}}
@media(max-width:820px){{.kit-bar-inner{{flex-direction:column;align-items:flex-start;}}.kit-bar-right{{width:100%;justify-content:space-between;}}}}
@media(max-width:480px){{.kit-bar-combo .kit-chip{{font-size:12px;}}.kit-bar-right{{flex-direction:column;align-items:flex-start;gap:10px;}}.kit-btn{{width:100%;}}}}

/* HERO */
.hero{{background:linear-gradient(160deg,#f8f8f8 0%,#eaf3ea 55%,#f8f8f8 100%);padding:64px 24px 56px;text-align:center;border-bottom:2px solid #d0e8d0;position:relative;overflow:hidden;}}
.hero::before{{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,rgba(26,107,31,.08) 0%,transparent 70%);pointer-events:none;}}
.hero-eyebrow{{font-size:11px;font-weight:700;letter-spacing:.15em;color:#1a6b1f;text-transform:uppercase;margin-bottom:16px;}}
.hero h1{{font-family:'Barlow',sans-serif;font-size:clamp(30px,6vw,60px);font-weight:800;text-transform:uppercase;letter-spacing:.03em;line-height:1.08;color:#111;position:relative;}}
.hero h1 em{{color:#1a6b1f;font-style:normal;}}
.hero-copy{{font-size:15px;color:#555;margin-top:14px;max-width:520px;margin-left:auto;margin-right:auto;line-height:1.6;}}
.hero-copy strong{{color:#222;}}
.hero-cta{{margin-top:28px;display:inline-block;background:#1a6b1f;color:#fff;font-family:'Barlow',sans-serif;font-size:14px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:14px 36px;cursor:pointer;border:none;transition:background .18s;}}
.hero-cta:hover{{background:#145218;}}
.hero-pills{{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:28px;}}
.pill{{background:#fff;border:1px solid #d0e8d0;padding:7px 16px;font-size:12px;color:#555;letter-spacing:.04em;}}
.pill strong{{color:#1a6b1f;}}
.hero-trust{{display:flex;gap:24px;justify-content:center;flex-wrap:wrap;margin-top:22px;border-top:1px solid #d0e8d0;padding-top:22px;}}
.hero-trust span{{font-size:12px;color:#777;letter-spacing:.05em;}}
.hero-trust span b{{color:#333;}}

/* SECTION */
.section{{padding:48px 24px;max-width:1240px;margin:0 auto;}}
.section-head{{font-family:'Barlow',sans-serif;font-size:clamp(16px,2.5vw,22px);font-weight:800;text-transform:uppercase;letter-spacing:.07em;color:#111;margin-bottom:20px;display:flex;align-items:center;gap:14px;}}
.section-head::after{{content:'';flex:1;height:1px;background:linear-gradient(to right,#1a6b1f,transparent);}}

/* TABS */
.tabs{{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:28px;}}
.tab{{background:#fff;border:1px solid #d8d8d8;color:#777;font-family:'Inter',sans-serif;font-size:11px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:9px 18px;cursor:pointer;transition:all .15s;}}
.tab:hover{{border-color:#1a6b1f;color:#1a6b1f;}}
.tab.active{{background:#1a6b1f;border-color:#1a6b1f;color:#fff;}}

/* GRID */
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px;}}

/* CARD */
.card{{background:#fff;border:1px solid #e0e0e0;display:flex;flex-direction:column;cursor:pointer;transition:border-color .2s,transform .2s,box-shadow .2s;}}
.card:hover{{border-color:#1a6b1f;transform:translateY(-3px);box-shadow:0 10px 36px rgba(26,107,31,.15);}}
.card:focus{{outline:2px solid #1a6b1f;outline-offset:2px;}}
.card.card-enter{{opacity:0;animation:cardEnter .55s cubic-bezier(.16,1,.3,1) forwards;}}
@keyframes cardEnter{{from{{opacity:0;transform:translateY(22px);}}to{{opacity:1;transform:translateY(0);}}}}

.card-img-wrap{{position:relative;background:#f8f8f8;aspect-ratio:1/1;overflow:hidden;}}
.card-img{{width:100%;height:100%;object-fit:contain;display:block;padding:8px;transition:opacity .25s,transform .4s cubic-bezier(.16,1,.3,1);}}
.card-img.card-img-hidden{{position:absolute;inset:0;opacity:0;pointer-events:none;}}
.card:hover .card-img{{transform:scale(1.05);}}

.badge-pct{{position:absolute;top:10px;left:10px;z-index:2;background:#1a6b1f;color:#fff;font-family:'Barlow',sans-serif;font-size:18px;font-weight:800;padding:4px 10px;line-height:1;}}
.badge-hot{{position:absolute;top:10px;right:10px;z-index:2;background:#111;color:#4ade80;font-size:10px;font-weight:700;padding:4px 8px;letter-spacing:.04em;border:1px solid #1a6b1f;}}
.badge-stock{{position:absolute;bottom:8px;left:50%;transform:translateX(-50%);z-index:3;background:rgba(17,17,17,.82);color:#facc15;font-size:9px;font-weight:700;padding:3px 9px;letter-spacing:.07em;white-space:nowrap;border:1px solid rgba(250,204,21,.35);backdrop-filter:blur(3px);}}
.card-video{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:8px;background:#f8f8f8;opacity:0;pointer-events:none;transition:opacity .3s;z-index:1;}}
.card-video.playing{{opacity:1;}}

.card-body{{padding:14px;display:flex;flex-direction:column;gap:7px;flex:1;}}
.card-tags{{display:flex;gap:4px;flex-wrap:wrap;}}
.tag{{font-size:10px;font-weight:700;letter-spacing:.07em;color:#888;border:1px solid #ddd;padding:2px 7px;text-transform:uppercase;}}
.card-name{{font-family:'Barlow',sans-serif;font-size:16px;font-weight:800;line-height:1.2;color:#111;text-transform:uppercase;letter-spacing:.02em;}}
.card-sub{{font-size:12px;color:#888;line-height:1.4;}}
.card-rating-row{{display:flex;align-items:center;gap:5px;}}
.star{{color:#ccc;font-size:13px;}}
.star.filled{{color:#1a6b1f;}}
.rating-count{{font-size:11px;color:#888;}}
.card-colors{{display:flex;gap:8px;align-items:center;}}
.card-colors-label{{font-size:11px;color:#888;letter-spacing:.02em;white-space:nowrap;}}
.card-colors-dots{{display:flex;gap:5px;align-items:center;}}
.swatch{{width:14px;height:14px;border-radius:50%;border:1.5px solid #ccc;display:inline-block;cursor:pointer;transition:border-color .15s,transform .15s;}}
.swatch:hover,.swatch.lg:hover{{border-color:#1a6b1f;transform:scale(1.3);}}
.swatch.swatch-active{{border-color:#1a6b1f;box-shadow:0 0 0 2px rgba(26,107,31,.35);}}
.swatch.lg{{width:18px;height:18px;}}
/* bolinhas do card são só exibição — sem clique, sem destaque */
.swatch-static{{cursor:default;}}
.swatch-static:hover{{border-color:#ccc;transform:none;}}
.card-preco{{display:flex;align-items:baseline;gap:9px;}}
.preco-de{{font-size:12px;color:#bbb;text-decoration:line-through;}}
.preco-por{{font-size:22px;font-weight:700;color:#1a6b1f;line-height:1;}}
.preco-parc{{font-size:11px;color:#888;}}
.card-spacer{{flex:1;}}
.btn-buy{{background:#1a6b1f;border:none;color:#fff;font-family:'Barlow',sans-serif;font-size:13px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;padding:13px;cursor:pointer;transition:background .18s;width:100%;}}
.btn-buy:hover,.btn-buy.full:hover{{background:#145218;}}
.btn-buy.full{{font-size:15px;padding:16px;}}

/* PORQUE BARATO */
.porque{{background:#fff;border-top:1px solid #e0e0e0;border-bottom:1px solid #e0e0e0;}}
.porque-inner{{max-width:1240px;margin:0 auto;padding:48px 24px;}}
.porque-grid{{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start;}}
.porque h2{{font-family:'Barlow',sans-serif;font-size:clamp(22px,3vw,32px);font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:#111;margin-bottom:16px;}}
.porque h2 em{{color:#1a6b1f;font-style:normal;}}
.porque p{{font-size:14px;color:#666;line-height:1.75;margin-bottom:12px;}}
.porque p strong{{color:#222;}}
.porque-items{{display:flex;flex-direction:column;gap:14px;}}
.porque-item{{background:#f5f5f5;border:1px solid #e0e0e0;border-left:3px solid #1a6b1f;padding:16px 18px;}}
.porque-item h4{{font-size:13px;font-weight:700;color:#111;margin-bottom:4px;letter-spacing:.03em;}}
.porque-item p{{font-size:12px;color:#666;line-height:1.6;margin:0;}}

/* INFO BLOCKS */
.info-blocks{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;}}
.info-block{{background:#fff;border:1px solid #e0e0e0;padding:20px;text-align:center;}}
.info-block .ib-icon{{font-size:28px;margin-bottom:10px;}}
.info-block h4{{font-family:'Barlow',sans-serif;font-size:14px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:#111;margin-bottom:6px;}}
.info-block p{{font-size:12px;color:#666;line-height:1.6;}}

/* FOOTER */
.footer{{background:#111;border-top:2px solid #1a6b1f;}}
.footer-inner{{max-width:1240px;margin:0 auto;padding:48px 24px 28px;display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:40px;}}
.footer-brand .logo{{font-size:18px;color:#fff;}}
.footer-brand .logo em{{color:#4ade80;}}
.footer-brand p{{font-size:12px;color:#888;line-height:1.7;margin-top:12px;max-width:260px;}}
.footer-col h5{{font-family:'Barlow',sans-serif;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#555;margin-bottom:14px;}}
.footer-col a{{display:block;font-size:12px;color:#555;text-decoration:none;margin-bottom:9px;transition:color .15s;}}
.footer-col a:hover{{color:#4ade80;}}
.footer-bottom{{max-width:1240px;margin:0 auto;padding:18px 24px;border-top:1px solid #222;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;}}
.footer-bottom p{{font-size:11px;color:#444;letter-spacing:.04em;}}
.footer-bottom p strong{{color:#666;}}

/* MODAL */
.modal{{display:none;position:fixed;inset:0;z-index:500;}}
.modal.open{{display:flex;align-items:center;justify-content:center;}}
.modal-backdrop{{position:absolute;inset:0;background:rgba(0,0,0,.7);cursor:pointer;animation:backdropIn .25s ease;}}
@keyframes backdropIn{{from{{opacity:0;}}to{{opacity:1;}}}}
.modal-box{{position:relative;background:#fff;border:1px solid #ddd;width:90%;max-width:900px;max-height:90vh;overflow-y:auto;z-index:1;animation:slideUp .28s cubic-bezier(.16,1,.3,1);}}
@keyframes slideUp{{from{{transform:translateY(28px) scale(.97);opacity:0;}}to{{transform:translateY(0) scale(1);opacity:1;}}}}
.modal-close{{position:absolute;top:14px;right:14px;background:#f0f0f0;border:1px solid #ddd;color:#555;font-size:18px;width:36px;height:36px;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:color .15s;z-index:2;}}
.modal-close:hover{{color:#1a6b1f;}}
.modal-layout{{display:grid;grid-template-columns:1fr 1fr;gap:0;}}
.modal-imgs{{background:#f5f5f5;padding:24px;display:flex;flex-direction:column;gap:12px;position:sticky;top:0;align-self:start;}}
.modal-media{{position:relative;width:100%;aspect-ratio:1/1;background:#f5f5f5;overflow:hidden;}}
.modal-img{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;display:block;}}
.modal-img.media-swap{{animation:mediaSwap .26s ease;}}
@keyframes mediaSwap{{from{{opacity:0;transform:scale(.98);}}to{{opacity:1;transform:scale(1);}}}}
/* vídeo na própria área principal — sem borda, sem player */
.modal-media-video{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;display:block;opacity:0;pointer-events:none;transition:opacity .3s;}}
.modal-media.show-video .modal-media-video{{opacity:1;}}
.modal-media.show-video .modal-img{{opacity:0;}}
.modal-thumbs{{display:flex;gap:8px;}}
.modal-thumb{{width:60px;height:60px;object-fit:contain;border:2px solid #ddd;cursor:pointer;padding:4px;background:#fff;transition:border-color .15s,transform .15s;flex-shrink:0;}}
.modal-thumb.active,.modal-thumb:hover{{border-color:#1a6b1f;}}
.modal-thumb:hover{{transform:translateY(-2px);}}
/* miniatura de vídeo: toque no celular ou hover no desktop */
.modal-thumb-video{{position:relative;padding:0;overflow:hidden;display:flex;align-items:center;justify-content:center;}}
.modal-thumb-video-bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:4px;opacity:.5;}}
.modal-thumb-play{{position:relative;z-index:1;width:26px;height:26px;border-radius:50%;background:#1a6b1f;color:#fff;font-size:10px;display:flex;align-items:center;justify-content:center;padding-left:2px;box-shadow:0 2px 8px rgba(0,0,0,.25);transition:transform .15s;}}
.modal-thumb-video:hover .modal-thumb-play,.modal-thumb-video.active .modal-thumb-play{{transform:scale(1.15);}}
.modal-thumb-video.active{{border-color:#1a6b1f;}}
.modal-info{{padding:28px;display:flex;flex-direction:column;gap:12px;}}
.modal-tags{{display:flex;gap:4px;flex-wrap:wrap;}}
.modal-name{{font-family:'Barlow',sans-serif;font-size:clamp(18px,2.5vw,26px);font-weight:800;text-transform:uppercase;letter-spacing:.02em;color:#111;line-height:1.15;}}
.modal-sub{{font-size:13px;color:#888;}}
.modal-rating{{display:flex;align-items:center;gap:6px;}}
.modal-sold{{display:inline-flex;align-items:center;gap:5px;background:#fff4e6;border:1px solid #ffd09b;border-radius:6px;padding:5px 10px;font-size:12px;color:#b35a00;font-weight:600;margin-top:2px;}}
.modal-sold strong{{color:#c4620a;font-size:13px;}}
.modal-desc{{font-size:13px;color:#666;line-height:1.7;border-top:1px solid #eee;border-bottom:1px solid #eee;padding:12px 0;}}
.modal-colors-label{{font-size:12px;color:#888;display:flex;align-items:center;gap:10px;}}
.modal-sizes-wrap{{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:8px;}}
.modal-sizes-label{{font-size:12px;color:#888;white-space:nowrap;}}
.modal-sizes{{display:flex;gap:6px;flex-wrap:wrap;}}
.size-btn{{background:#fff;border:1px solid #ccc;color:#444;font-family:'Inter',sans-serif;font-size:12px;font-weight:600;padding:5px 11px;cursor:pointer;transition:all .15s;letter-spacing:.03em;}}
.size-btn:hover{{border-color:#1a6b1f;color:#1a6b1f;}}
.size-btn.size-active{{border-color:#1a6b1f;background:#1a6b1f;color:#fff;}}
.size-btn.size-single{{cursor:default;}}
.size-btn.size-single:hover{{border-color:#1a6b1f;color:#fff;}}
.modal-colors{{display:flex;gap:6px;}}
.modal-preco-wrap{{display:flex;align-items:baseline;gap:12px;}}
.modal-trust{{display:flex;gap:14px;flex-wrap:wrap;padding:10px 0;border-top:1px solid #eee;border-bottom:1px solid #eee;}}
.modal-trust span{{font-size:11px;color:#666;letter-spacing:.04em;}}
.modal-specs-wrap{{border:1px solid #eee;}}
.modal-specs-wrap summary{{padding:12px 16px;cursor:pointer;font-size:12px;font-weight:700;color:#888;letter-spacing:.06em;text-transform:uppercase;}}
.modal-specs-wrap summary:hover{{color:#1a6b1f;}}
.specs-table{{width:100%;border-collapse:collapse;}}
.spec-k,.spec-v{{padding:8px 16px;font-size:12px;border-top:1px solid #f0f0f0;}}
.spec-k{{color:#888;width:45%;}}
.spec-v{{color:#222;}}
.modal-reviews{{display:flex;flex-direction:column;gap:12px;}}
.reviews-title{{font-family:'Barlow',sans-serif;font-size:14px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:#111;padding-top:4px;}}
.review{{background:#f8f8f8;border:1px solid #eee;padding:14px;}}
.review-top{{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px;}}
.review-name{{font-size:12px;font-weight:700;color:#333;}}
.review-stars{{display:flex;gap:2px;}}
.review-text{{font-size:12px;color:#666;line-height:1.6;}}

/* LEGAL PAGES */
.legal-page{{display:none;position:fixed;inset:0;background:#f5f5f5;z-index:600;overflow-y:auto;}}
.legal-page.open{{display:block;}}
.legal-inner{{max-width:760px;margin:0 auto;padding:48px 24px;}}
.legal-back{{background:none;border:1px solid #ccc;color:#555;font-size:12px;padding:8px 16px;cursor:pointer;margin-bottom:32px;letter-spacing:.06em;text-transform:uppercase;transition:color .15s,border-color .15s;}}
.legal-back:hover{{color:#1a6b1f;border-color:#1a6b1f;}}
.legal-inner h1{{font-family:'Barlow',sans-serif;font-size:28px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:#111;margin-bottom:8px;}}
.legal-inner h2{{font-family:'Barlow',sans-serif;font-size:16px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:#1a6b1f;margin:28px 0 10px;}}
.legal-inner p,.legal-inner li{{font-size:14px;color:#555;line-height:1.8;margin-bottom:10px;}}
.legal-inner ul{{padding-left:20px;}}
.legal-date{{font-size:11px;color:#999;letter-spacing:.06em;margin-bottom:32px;}}

/* RESPONSIVE */
@media(max-width:860px){{
  .modal-layout{{grid-template-columns:1fr;}}
  .modal-imgs{{position:relative;}}
  .porque-grid{{grid-template-columns:1fr;gap:24px;}}
  .footer-inner{{grid-template-columns:1fr 1fr;}}
  .topbar-nav{{display:none;}}
}}
@media(max-width:600px){{
  .grid{{grid-template-columns:repeat(2,1fr);gap:10px;}}
  .card-body{{padding:10px;}}
  .card-name{{font-size:13px;}}
  .preco-por{{font-size:18px;}}
  .btn-buy{{font-size:11px;padding:11px;}}
  .footer-inner{{grid-template-columns:1fr;gap:28px;}}
  .footer-bottom{{flex-direction:column;text-align:center;}}
}}
@media(max-width:340px){{
  .grid{{grid-template-columns:1fr;}}
}}

/* CARRINHO */
.cart-overlay{{position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:1100;opacity:0;pointer-events:none;transition:opacity .25s;}}
.cart-overlay.open{{opacity:1;pointer-events:all;}}
.cart-drawer{{position:fixed;top:0;right:0;width:min(420px,100vw);height:100%;background:#fafafa;z-index:1101;display:flex;flex-direction:column;box-shadow:-8px 0 48px rgba(0,0,0,.14);transform:translateX(100%);transition:transform .3s cubic-bezier(.4,0,.2,1);}}
.cart-drawer.open{{transform:translateX(0);}}
.cart-header{{display:flex;align-items:center;justify-content:space-between;padding:20px 22px 16px;border-bottom:1px solid #ececec;background:#fff;}}
.cart-title{{font-family:'Barlow',sans-serif;font-size:15px;font-weight:800;text-transform:uppercase;letter-spacing:.08em;color:#111;display:flex;align-items:center;gap:8px;}}
.cart-title-count{{font-size:11px;font-weight:700;background:#1a6b1f;color:#fff;border-radius:99px;padding:1px 7px;letter-spacing:.04em;}}
.cart-close{{background:none;border:none;cursor:pointer;color:#999;padding:6px;border-radius:6px;transition:background .15s,color .15s;display:flex;align-items:center;justify-content:center;}}
.cart-close:hover{{background:#f0f0f0;color:#111;}}
.cart-items{{flex:1;overflow-y:auto;padding:12px 16px;display:flex;flex-direction:column;gap:0;}}
/* estado vazio */
.cart-empty-state{{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:8px;padding-bottom:40px;}}
.cart-empty-icon{{font-size:40px;opacity:.25;}}
.cart-empty-title{{font-family:'Barlow',sans-serif;font-size:15px;font-weight:800;color:#333;letter-spacing:.04em;text-transform:uppercase;}}
.cart-empty-sub{{font-size:12px;color:#aaa;}}
/* item */
.cart-item{{display:flex;align-items:flex-start;gap:12px;padding:14px 6px;border-bottom:1px solid #ececec;position:relative;transition:opacity .2s,transform .2s;}}
.cart-item-removing{{opacity:0;transform:translateX(16px);}}
.cart-item-img-wrap{{width:76px;height:76px;background:#fff;border:1px solid #e8e8e8;border-radius:4px;overflow:hidden;flex-shrink:0;}}
.cart-item-img{{width:100%;height:100%;object-fit:contain;padding:4px;}}
.cart-item-body{{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px;}}
.cart-item-name{{font-size:13px;font-weight:700;color:#111;line-height:1.35;}}
.cart-item-meta{{display:flex;gap:5px;flex-wrap:wrap;}}
.cart-meta-pill{{font-size:10px;font-weight:600;color:#555;background:#f0f0f0;border-radius:4px;padding:2px 7px;letter-spacing:.03em;}}
.cart-item-bottom{{display:flex;align-items:center;justify-content:space-between;margin-top:4px;}}
.cart-qty-wrap{{display:flex;align-items:center;gap:0;border:1px solid #ddd;border-radius:6px;overflow:hidden;background:#fff;}}
.cart-qty-btn{{width:28px;height:28px;border:none;background:transparent;font-size:16px;cursor:pointer;color:#444;transition:background .15s;line-height:1;}}
.cart-qty-btn:hover{{background:#f0f0f0;}}
.cart-qty-val{{font-size:13px;font-weight:700;min-width:26px;text-align:center;color:#111;}}
.cart-item-price{{font-size:14px;font-weight:800;color:#1a6b1f;font-family:'Barlow',sans-serif;}}
.cart-item-remove{{position:absolute;top:12px;right:0;background:none;border:none;cursor:pointer;color:#ccc;padding:4px;border-radius:4px;transition:color .15s,background .15s;display:flex;align-items:center;justify-content:center;}}
.cart-item-remove:hover{{color:#e00;background:#fff5f5;}}
/* rodapé */
.cart-footer{{padding:16px 22px;border-top:1px solid #ececec;display:flex;flex-direction:column;gap:10px;background:#fff;}}
.cart-coupon{{display:flex;gap:8px;}}
.coupon-input{{flex:1;border:1px solid #d8d8d8;border-radius:7px;padding:10px 12px;font-size:13px;font-family:'Inter',sans-serif;text-transform:uppercase;letter-spacing:.04em;outline:none;transition:border-color .15s;}}
.coupon-input:focus{{border-color:#1a6b1f;}}
.coupon-btn{{background:#111;color:#fff;border:none;border-radius:7px;padding:0 18px;font-family:'Barlow',sans-serif;font-size:12px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;cursor:pointer;transition:background .15s;}}
.coupon-btn:hover{{background:#1a6b1f;}}
.coupon-msg{{font-size:12px;font-weight:600;letter-spacing:.02em;display:none;}}
.coupon-msg.ok{{display:block;color:#1a6b1f;}}
.coupon-msg.err{{display:block;color:#c0392b;}}
.cart-subtotal-row,.cart-discount-row{{display:flex;justify-content:space-between;align-items:baseline;font-size:13px;color:#777;}}
.cart-discount-row{{color:#1a6b1f;font-weight:700;}}
.cart-total-row{{display:flex;justify-content:space-between;align-items:baseline;}}
.cart-total-label{{font-size:12px;font-weight:600;color:#888;text-transform:uppercase;letter-spacing:.06em;}}
.cart-total-val{{font-family:'Barlow',sans-serif;font-size:22px;font-weight:800;color:#1a6b1f;}}
.cart-note{{font-size:10px;color:#bbb;text-align:center;letter-spacing:.03em;}}
.cart-kit-imgs{{display:flex;gap:2px;align-items:center;justify-content:center;background:#f6f6f6;padding:3px;}}
.cart-kit-img{{width:30%;height:auto;object-fit:contain;}}
.coupon-card{{display:flex;align-items:stretch;gap:0;border:2px dashed #1a6b1f;border-radius:12px;overflow:hidden;margin:18px 0;background:#f4faf4;}}
.coupon-card-left{{background:#1a6b1f;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:18px 22px;min-width:96px;}}
.coupon-card-off{{font-family:'Barlow',sans-serif;font-size:36px;font-weight:800;line-height:.9;}}
.coupon-card-off-sub{{font-size:13px;font-weight:700;letter-spacing:.1em;}}
.coupon-card-mid{{padding:16px 20px;}}
.coupon-card-code{{font-family:'Barlow',sans-serif;font-size:22px;font-weight:800;letter-spacing:.08em;color:#1a6b1f;margin-bottom:6px;}}
.coupon-card-desc{{font-size:13px;color:#555;line-height:1.5;margin-bottom:8px;}}
.coupon-card-how{{font-size:12px;color:#777;line-height:1.5;}}
/* FAB */
.cart-fab{{position:fixed;bottom:24px;right:24px;z-index:1050;background:#1a6b1f;color:#fff;border:none;border-radius:50px;padding:13px 20px;font-family:'Barlow',sans-serif;font-size:14px;font-weight:800;letter-spacing:.05em;cursor:pointer;box-shadow:0 4px 24px rgba(26,107,31,.45);transition:background .18s,transform .15s,box-shadow .18s;display:flex;align-items:center;gap:8px;}}
.cart-fab:hover{{background:#145218;transform:translateY(-2px);box-shadow:0 8px 32px rgba(26,107,31,.5);}}
/* SUPORTE / CHAT */
.support-fab{{position:fixed;bottom:24px;left:24px;z-index:1050;width:54px;height:54px;background:#1a6b1f;border:none;border-radius:50%;cursor:pointer;box-shadow:0 4px 24px rgba(26,107,31,.45);display:flex;align-items:center;justify-content:center;transition:background .18s,transform .15s;}}
.support-fab:hover{{background:#145218;transform:translateY(-2px);}}
.support-fab-dot{{position:absolute;top:10px;right:10px;width:11px;height:11px;border-radius:50%;background:#4ade80;border:2px solid #1a6b1f;}}
.support-fab-dot.off{{background:#bbb;}}
.support-panel{{position:fixed;bottom:88px;left:24px;z-index:1055;width:340px;max-width:calc(100vw - 48px);background:#fff;border-radius:14px;box-shadow:0 18px 60px rgba(0,0,0,.3);display:none;flex-direction:column;overflow:hidden;animation:slideUp .25s ease;}}
.support-panel.open{{display:flex;}}
.support-head{{background:#1a6b1f;color:#fff;padding:13px 16px;display:flex;align-items:center;justify-content:space-between;}}
.support-head-left{{display:flex;align-items:center;gap:11px;}}
.support-avatar{{width:38px;height:38px;border-radius:50%;background:#fff;color:#1a6b1f;font-family:'Barlow',sans-serif;font-size:19px;font-weight:800;display:flex;align-items:center;justify-content:center;}}
.support-name{{font-family:'Barlow',sans-serif;font-size:15px;font-weight:800;letter-spacing:.02em;}}
.support-status{{font-size:11px;display:flex;align-items:center;gap:5px;opacity:.9;margin-top:1px;}}
.support-status-dot{{width:7px;height:7px;border-radius:50%;background:#4ade80;}}
.support-status.off .support-status-dot{{background:#d1d1d1;}}
.support-close{{background:none;border:none;color:#fff;font-size:16px;cursor:pointer;opacity:.85;}}
.support-close:hover{{opacity:1;}}
.support-body{{padding:16px;height:300px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;background:#f7f8f7;}}
.sup-msg{{max-width:82%;padding:9px 13px;border-radius:12px;font-size:13px;line-height:1.45;}}
.sup-msg.bot{{align-self:flex-start;background:#fff;border:1px solid #e8e8e8;color:#333;border-bottom-left-radius:3px;}}
.sup-msg.user{{align-self:flex-end;background:#1a6b1f;color:#fff;border-bottom-right-radius:3px;}}
.sup-msg.queue{{align-self:flex-start;background:#fff8e6;border:1px solid #f0d98a;color:#7a5c00;border-bottom-left-radius:3px;font-weight:600;}}
.sup-time{{font-size:10px;color:#aaa;align-self:center;margin:2px 0;}}
.support-input-row{{display:flex;gap:8px;padding:11px 12px;border-top:1px solid #ececec;background:#fff;}}
.support-input{{flex:1;border:1px solid #d8d8d8;border-radius:22px;padding:10px 15px;font-size:13px;font-family:'Inter',sans-serif;outline:none;transition:border-color .15s;}}
.support-input:focus{{border-color:#1a6b1f;}}
.support-send{{width:40px;height:40px;flex-shrink:0;border-radius:50%;background:#1a6b1f;color:#fff;border:none;font-size:15px;cursor:pointer;transition:background .15s;}}
.support-send:hover{{background:#145218;}}
@media(max-width:480px){{.support-panel{{left:12px;right:12px;width:auto;bottom:84px;}}.support-fab{{left:16px;bottom:16px;}}}}
.cart-fab-count{{background:#fff;color:#1a6b1f;border-radius:50%;width:20px;height:20px;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:800;}}
/* TOAST — mini-card */
.cart-toast{{position:fixed;bottom:88px;right:24px;z-index:1200;opacity:0;pointer-events:none;transition:opacity .28s,transform .28s;transform:translateY(10px);max-width:300px;}}
.cart-toast.show{{opacity:1;pointer-events:all;transform:translateY(0);}}
.toast-inner{{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #e8e8e8;border-left:4px solid #1a6b1f;border-radius:8px;box-shadow:0 8px 32px rgba(0,0,0,.13);padding:10px 12px;}}
.toast-img{{width:44px;height:44px;object-fit:contain;background:#f5f5f5;border-radius:4px;padding:3px;flex-shrink:0;}}
.toast-body{{flex:1;min-width:0;}}
.toast-label{{font-size:10px;font-weight:700;color:#1a6b1f;text-transform:uppercase;letter-spacing:.06em;}}
.toast-name{{font-size:12px;font-weight:700;color:#111;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}}
.toast-meta{{font-size:10px;color:#888;}}
.toast-view{{background:#1a6b1f;color:#fff;border:none;border-radius:5px;font-size:11px;font-weight:700;padding:5px 10px;cursor:pointer;white-space:nowrap;font-family:'Barlow',sans-serif;letter-spacing:.04em;flex-shrink:0;}}
.toast-view:hover{{background:#145218;}}
.toast-warn{{background:#fff8e1;border:1px solid #ffd54f;border-left:4px solid #f57c00;border-radius:8px;padding:10px 14px;font-size:12px;color:#5d4037;font-weight:600;box-shadow:0 4px 16px rgba(0,0,0,.08);}}
/* animações */
.btn-shake{{animation:shake .35s ease;}}
@keyframes shake{{0%,100%{{transform:translateX(0);}}25%{{transform:translateX(-6px);}}75%{{transform:translateX(6px);}}}}

/* CHECKOUT — modal dados do comprador */
.checkout-overlay{{position:fixed;inset:0;background:rgba(0,0,0,.65);z-index:2000;display:none;align-items:center;justify-content:center;}}
.checkout-overlay.open{{display:flex;}}
.checkout-box{{background:#fff;border-radius:16px;padding:32px 28px 28px;width:min(440px,94vw);box-shadow:0 24px 64px rgba(0,0,0,.22);animation:slideUp .28s cubic-bezier(.16,1,.3,1);position:relative;}}
.checkout-box h3{{font-family:'Barlow',sans-serif;font-size:18px;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:#111;margin:0 0 4px;}}
.checkout-box .checkout-sub{{font-size:12px;color:#888;margin:0 0 20px;}}
.checkout-close{{position:absolute;top:14px;right:14px;background:#f0f0f0;border:1px solid #ddd;color:#555;font-size:16px;width:32px;height:32px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;}}
.checkout-close:hover{{color:#1a6b1f;}}
.checkout-field{{margin-bottom:14px;}}
.checkout-field label{{display:block;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#555;margin-bottom:5px;}}
.checkout-field input{{width:100%;box-sizing:border-box;border:1px solid #d8d8d8;border-radius:8px;padding:11px 13px;font-size:14px;font-family:'Inter',sans-serif;outline:none;transition:border-color .15s;}}
.checkout-field input:focus{{border-color:#1a6b1f;}}
.checkout-field input.err{{border-color:#e53935;}}
.checkout-err{{font-size:11px;color:#e53935;margin-top:3px;display:none;}}
.checkout-err.show{{display:block;}}
.checkout-total-row{{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid #ececec;padding-top:14px;margin-top:4px;margin-bottom:16px;}}
.checkout-total-label{{font-size:12px;color:#888;font-weight:600;}}
.checkout-total-val{{font-family:'Barlow',sans-serif;font-size:22px;font-weight:800;color:#1a6b1f;}}
.checkout-btn{{width:100%;background:#1a6b1f;color:#fff;border:none;border-radius:9px;padding:15px;font-family:'Barlow',sans-serif;font-size:14px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;cursor:pointer;transition:background .15s;display:flex;align-items:center;justify-content:center;gap:8px;}}
.checkout-btn:hover{{background:#145218;}}
.checkout-btn:disabled{{background:#aaa;cursor:not-allowed;}}
.checkout-btn .spinner{{width:16px;height:16px;border:2px solid rgba(255,255,255,.4);border-top-color:#fff;border-radius:50%;animation:spin .7s linear infinite;display:none;}}
.checkout-btn.loading .spinner{{display:inline-block;}}
.checkout-btn.loading .btn-label{{opacity:.7;}}
@keyframes spin{{to{{transform:rotate(360deg);}}}}

/* CHECKOUT — modal PIX */
.pix-overlay{{position:fixed;inset:0;background:rgba(0,0,0,.65);z-index:2100;display:none;align-items:center;justify-content:center;}}
.pix-overlay.open{{display:flex;}}
.pix-box{{background:#fff;border-radius:16px;padding:28px 24px 24px;width:min(400px,94vw);box-shadow:0 24px 64px rgba(0,0,0,.22);animation:slideUp .28s cubic-bezier(.16,1,.3,1);text-align:center;}}
.pix-logo{{font-size:32px;margin-bottom:4px;}}
.pix-box h3{{font-family:'Barlow',sans-serif;font-size:17px;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:#111;margin:0 0 4px;}}
.pix-box .pix-sub{{font-size:12px;color:#777;margin:0 0 20px;}}
.pix-qr{{width:200px;height:200px;margin:0 auto 16px;border:3px solid #1a6b1f;border-radius:12px;overflow:hidden;background:#f5f5f5;display:flex;align-items:center;justify-content:center;}}
.pix-qr canvas,.pix-qr img{{width:100%;height:100%;}}
.pix-code-label{{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#555;margin-bottom:6px;}}
.pix-code-wrap{{display:flex;gap:6px;align-items:stretch;margin-bottom:16px;}}
.pix-code-input{{flex:1;border:1px solid #ddd;border-radius:7px;padding:9px 11px;font-size:11px;font-family:monospace;color:#333;background:#fafafa;text-overflow:ellipsis;overflow:hidden;white-space:nowrap;cursor:text;user-select:all;}}
.pix-copy-btn{{background:#1a6b1f;color:#fff;border:none;border-radius:7px;padding:0 14px;font-family:'Barlow',sans-serif;font-size:11px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;cursor:pointer;white-space:nowrap;transition:background .15s;}}
.pix-copy-btn:hover{{background:#145218;}}
.pix-copy-btn.copied{{background:#145218;}}
.pix-total{{font-family:'Barlow',sans-serif;font-size:20px;font-weight:800;color:#1a6b1f;margin-bottom:4px;}}
.pix-info{{font-size:12px;color:#888;line-height:1.6;margin-bottom:16px;}}
.pix-steps{{background:#f0f9f0;border-radius:10px;padding:12px 14px;text-align:left;margin-bottom:16px;}}
.pix-steps p{{font-size:12px;font-weight:700;color:#1a6b1f;text-transform:uppercase;letter-spacing:.05em;margin:0 0 7px;}}
.pix-steps ol{{margin:0;padding-left:18px;}}
.pix-steps li{{font-size:12px;color:#444;line-height:1.65;}}
.pix-close-btn{{width:100%;background:#f0f0f0;color:#555;border:none;border-radius:9px;padding:12px;font-family:'Barlow',sans-serif;font-size:13px;font-weight:700;cursor:pointer;transition:background .15s;}}
.pix-close-btn:hover{{background:#e0e0e0;}}
"""

JS = r"""
// ── CATÁLOGO ──────────────────────────────────────────────────────────────────
var CATALOG = """ + modal_js_data + r""";

// ── HELPERS ───────────────────────────────────────────────────────────────────
function priceNum(str){return parseFloat(str.replace(/[^\d,]/g,'').replace(',','.')) || 0;}
function fmtPrice(n){return 'R$ '+n.toFixed(2).replace('.',',');}

// ── CARRINHO ──────────────────────────────────────────────────────────────────
var cart=[];

function openCart(){
  document.getElementById('cart-drawer').classList.add('open');
  document.getElementById('cart-overlay').classList.add('open');
  document.body.style.overflow='hidden';
}
function closeCart(){
  document.getElementById('cart-drawer').classList.remove('open');
  document.getElementById('cart-overlay').classList.remove('open');
  if(!document.querySelector('.modal.open')) document.body.style.overflow='';
}

function updateFab(){
  var total=cart.reduce(function(a,i){return a+i.qty;},0);
  var fab=document.getElementById('cart-fab');
  document.getElementById('cart-fab-count').textContent=total;
  var tc=document.getElementById('cart-title-count');
  if(tc) tc.textContent=total;
  fab.style.display=total>0?'flex':'none';
}

function renderCart(){
  var el=document.getElementById('cart-items');
  var footer=document.getElementById('cart-footer');
  if(cart.length===0){
    el.innerHTML='<div class="cart-empty-state"><div class="cart-empty-icon">🛒</div><p class="cart-empty-title">Carrinho vazio</p><p class="cart-empty-sub">Adicione produtos para continuar</p></div>';
    footer.style.display='none';
    // carrinho vazio zera o cupom — precisa aplicar de novo na próxima compra
    couponApplied=null;
    var cm=document.getElementById('coupon-msg'); if(cm){cm.className='coupon-msg';cm.textContent='';}
    var ci=document.getElementById('coupon-input'); if(ci) ci.value='';
    return;
  }
  footer.style.display='flex';
  var total=0;
  el.innerHTML=cart.map(function(item,idx){
    var sub=priceNum(item.price)*item.qty;
    total+=sub;
    var imgHtml;
    if(item.kitImgs){
      imgHtml='<div class="cart-item-img-wrap cart-kit-imgs">'+item.kitImgs.map(function(s){return '<img class="cart-kit-img" src="'+s+'" alt=""/>';}).join('')+'</div>';
    } else {
      imgHtml='<div class="cart-item-img-wrap"><img class="cart-item-img" src="'+item.img+'" alt="'+item.name+'"/></div>';
    }
    return '<div class="cart-item" id="citem-'+idx+'">'+
      imgHtml+
      '<div class="cart-item-body">'+
        '<div class="cart-item-name">'+item.name+'</div>'+
        '<div class="cart-item-meta">'+(item.meta?('<span class="cart-meta-pill">'+item.meta+'</span>'):('<span class="cart-meta-pill">'+item.color+'</span><span class="cart-meta-pill">Tam. '+item.size+'</span>'))+'</div>'+
        '<div class="cart-item-bottom">'+
          '<div class="cart-qty-wrap">'+
            '<button class="cart-qty-btn" onclick="changeQty('+idx+',-1)" aria-label="diminuir">−</button>'+
            '<span class="cart-qty-val">'+item.qty+'</span>'+
            '<button class="cart-qty-btn" onclick="changeQty('+idx+',1)" aria-label="aumentar">+</button>'+
          '</div>'+
          '<div class="cart-item-price">'+fmtPrice(sub)+'</div>'+
        '</div>'+
      '</div>'+
      '<button class="cart-item-remove" onclick="removeItem('+idx+')" aria-label="Remover">'+
        '<svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M1 1l12 12M13 1L1 13" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'+
      '</button>'+
    '</div>';
  }).join('');
  // subtotal + cupom
  var subRow=document.getElementById('cart-subtotal-row');
  var discRow=document.getElementById('cart-discount-row');
  var finalTotal=total;
  if(couponApplied){
    var desconto=total*COUPONS[couponApplied];
    finalTotal=total-desconto;
    subRow.style.display='flex';
    document.getElementById('cart-subtotal-val').textContent=fmtPrice(total);
    discRow.style.display='flex';
    document.getElementById('cart-discount-label').textContent='Cupom '+couponApplied+' (-'+Math.round(COUPONS[couponApplied]*100)+'%)';
    document.getElementById('cart-discount-val').textContent='− '+fmtPrice(desconto);
  } else {
    subRow.style.display='none';
    discRow.style.display='none';
  }
  document.getElementById('cart-total-val').textContent=fmtPrice(finalTotal);
}

var COUPONS={'DESCONTO10':0.10};
var couponApplied=null;
function applyCoupon(){
  var inp=document.getElementById('coupon-input');
  var msg=document.getElementById('coupon-msg');
  var code=(inp.value||'').trim().toUpperCase();
  if(!code){ msg.className='coupon-msg err'; msg.textContent='Digite um código de cupom.'; return; }
  if(COUPONS[code]!==undefined){
    couponApplied=code;
    msg.className='coupon-msg ok';
    msg.textContent='✓ Cupom '+code+' aplicado — '+Math.round(COUPONS[code]*100)+'% de desconto no total!';
    renderCart();
  } else {
    couponApplied=null;
    msg.className='coupon-msg err';
    msg.textContent='✗ Cupom inválido ou expirado.';
    renderCart();
  }
}

function changeQty(idx,delta){
  if(!cart[idx]) return;
  var nq=cart[idx].qty+delta;
  if(nq<1){removeItem(idx);return;}
  cart[idx].qty=nq;
  renderCart();updateFab();
}
function removeItem(idx){
  var el=document.getElementById('citem-'+idx);
  if(el){el.classList.add('cart-item-removing');setTimeout(function(){cart.splice(idx,1);renderCart();updateFab();},220);}
  else{cart.splice(idx,1);renderCart();updateFab();}
}

// ── TOAST (mini-card, não texto puro) ─────────────────────────────────────────
function addKitToCart(){
  function im(id){return (CATALOG[id]&&CATALOG[id].imgs)?CATALOG[id].imgs[0]:'';}
  var kitImgs=[im('calca'),im('jaqueta'),im('bota')];
  var existing=null;
  for(var i=0;i<cart.length;i++){ if(cart[i].id==='kit-tatico'){existing=cart[i];break;} }
  if(existing){existing.qty++;}
  else{cart.push({id:'kit-tatico',name:'Kit Tático Completo',price:'R$ 149,90',color:'Calça + Jaqueta + Bota',size:'Combo',meta:'🔥 Combo: Calça + Jaqueta + Bota',img:kitImgs[1],kitImgs:kitImgs,qty:1});}
  renderCart();updateFab();
  showAddedToast({img:kitImgs[1],name:'Kit Tático Completo',meta:'Combo: Calça + Jaqueta + Bota'});
  openCart();
}
function showAddedToast(item){
  var t=document.getElementById('cart-toast');
  t.innerHTML=
    '<div class="toast-inner">'+
      '<img class="toast-img" src="'+item.img+'" alt=""/>'+
      '<div class="toast-body">'+
        '<div class="toast-label">✓ Adicionado ao carrinho</div>'+
        '<div class="toast-name">'+item.name+'</div>'+
        '<div class="toast-meta">'+(item.meta||(item.color+' · Tam. '+item.size))+'</div>'+
      '</div>'+
      '<button class="toast-view" onclick="openCart()">Ver carrinho</button>'+
    '</div>';
  t.classList.add('show');
  clearTimeout(t._timer);
  t._timer=setTimeout(function(){t.classList.remove('show');},3400);
}
function showWarnToast(msg){
  var t=document.getElementById('cart-toast');
  t.innerHTML='<div class="toast-warn">'+msg+'</div>';
  t.classList.add('show');
  clearTimeout(t._timer);
  t._timer=setTimeout(function(){t.classList.remove('show');},2600);
}

function addToCart(id){
  var modalEl=document.getElementById('modal-'+id);
  var activeSwatch=modalEl.querySelector('.modal-colors .swatch.swatch-active');
  var color=activeSwatch?activeSwatch.getAttribute('data-colorname'):'';
  var activeSize=modalEl.querySelector('.size-btn.size-active');
  var size=activeSize?activeSize.textContent.trim():'';
  var btn=document.getElementById('btn-add-'+id);

  if(!color||!size){
    btn.classList.remove('btn-shake');
    void btn.offsetWidth;
    btn.classList.add('btn-shake');
    showWarnToast('⚠️ Selecione cor e tamanho antes de adicionar.');
    return;
  }

  var info=CATALOG[id];
  var name=info?info.name:id;
  var price=info?info.price:'';
  // pega imagem pelo índice do swatch ativo (fonte de verdade = CATALOG.imgs)
  var swatchIdx=0;
  var allSwatches=modalEl.querySelectorAll('.modal-colors .swatch');
  allSwatches.forEach(function(s,i){if(s.classList.contains('swatch-active')) swatchIdx=i;});
  var img=(info&&info.imgs&&info.imgs[swatchIdx])?info.imgs[swatchIdx]:'';

  var existing=null;
  for(var i=0;i<cart.length;i++){
    if(cart[i].id===id&&cart[i].color===color&&cart[i].size===size){existing=cart[i];break;}
  }
  if(existing){existing.qty++;}
  else{cart.push({id:id,name:name,price:price,color:color,size:size,img:img,qty:1});}

  renderCart();updateFab();
  showAddedToast({img:img,name:name,color:color,size:size});

  // feedback botão
  var orig=btn.innerHTML;
  btn.innerHTML='<svg width="16" height="16" viewBox="0 0 16 16" fill="none" style="vertical-align:-2px"><path d="M2 8l4 4 8-8" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg> Adicionado!';
  btn.style.background='#145218';
  btn.disabled=true;
  setTimeout(function(){btn.innerHTML=orig;btn.style.background='';btn.disabled=false;},2000);
}

// ── CHECKOUT ──────────────────────────────────────────────────────────────────
function finalizarCompra(){
  if(cart.length===0) return;

  // calcula total para exibir no modal de dados
  var subtotal=cart.reduce(function(a,i){return a+priceNum(i.price)*i.qty;},0);
  var total=subtotal;
  if(couponApplied && COUPONS[couponApplied]){
    total=subtotal*(1-COUPONS[couponApplied]);
  }
  document.getElementById('checkout-total-val').textContent=fmtPrice(total);

  // limpa erros anteriores
  ['checkout-name','checkout-cpf','checkout-email','checkout-phone'].forEach(function(id){
    var inp=document.getElementById(id);
    if(inp){inp.classList.remove('err');}
  });
  document.querySelectorAll('.checkout-err').forEach(function(e){e.classList.remove('show');});

  // abre modal de dados do comprador
  document.getElementById('checkout-overlay').classList.add('open');
  document.body.style.overflow='hidden';
  document.getElementById('checkout-name').focus();
}

function closeCheckout(){
  document.getElementById('checkout-overlay').classList.remove('open');
  if(!document.getElementById('cart-drawer').classList.contains('open'))
    document.body.style.overflow='';
}

function closePix(){
  document.getElementById('pix-overlay').classList.remove('open');
  document.body.style.overflow='';
}

function maskCpf(v){
  v=v.replace(/\D/g,'').slice(0,11);
  if(v.length>9) return v.replace(/(\d{3})(\d{3})(\d{3})(\d{1,2})/,'$1.$2.$3-$4');
  if(v.length>6) return v.replace(/(\d{3})(\d{3})(\d{1,3})/,'$1.$2.$3');
  if(v.length>3) return v.replace(/(\d{3})(\d{1,3})/,'$1.$2');
  return v;
}

function maskPhone(v){
  v=v.replace(/\D/g,'').slice(0,11);
  if(v.length>10) return v.replace(/(\d{2})(\d{5})(\d{4})/,'($1) $2-$3');
  if(v.length>6)  return v.replace(/(\d{2})(\d{4,5})(\d{0,4})/,'($1) $2-$3');
  if(v.length>2)  return v.replace(/(\d{2})(\d*)/,'($1) $2');
  return v;
}

(function(){
  // máscaras ao digitar
  var cpfEl=document.getElementById('checkout-cpf');
  var phoneEl=document.getElementById('checkout-phone');
  if(cpfEl) cpfEl.addEventListener('input',function(){this.value=maskCpf(this.value);});
  if(phoneEl) phoneEl.addEventListener('input',function(){this.value=maskPhone(this.value);});
})();

function submitCheckout(){
  // coleta e valida
  var name=(document.getElementById('checkout-name').value||'').trim();
  var cpf=(document.getElementById('checkout-cpf').value||'').replace(/\D/g,'');
  var email=(document.getElementById('checkout-email').value||'').trim();
  var phone=(document.getElementById('checkout-phone').value||'').replace(/\D/g,'');

  var ok=true;
  function fieldErr(id,msg){
    var inp=document.getElementById(id);
    var err=document.getElementById(id+'-err');
    if(inp) inp.classList.add('err');
    if(err){err.textContent=msg;err.classList.add('show');}
    ok=false;
  }

  if(name.length<3) fieldErr('checkout-name','Informe seu nome completo');
  if(cpf.length!==11) fieldErr('checkout-cpf','CPF inválido (11 dígitos)');
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) fieldErr('checkout-email','E-mail inválido');
  // telefone é opcional mas se preenchido deve ter 10-11 dígitos
  if(phone && (phone.length<10||phone.length>11)) fieldErr('checkout-phone','Telefone inválido');

  if(!ok) return;

  // loading state
  var btn=document.getElementById('checkout-submit');
  btn.disabled=true;
  btn.classList.add('loading');

  var subtotal=cart.reduce(function(a,i){return a+priceNum(i.price)*i.qty;},0);
  var total=subtotal;
  if(couponApplied && COUPONS[couponApplied]) total=subtotal*(1-COUPONS[couponApplied]);

  fetch('/api/checkout',{
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body:JSON.stringify({
      cart:cart.map(function(i){return {id:i.id,name:i.name,price:i.price,qty:i.qty};}),
      coupon:couponApplied||null,
      buyer:{name:name,document:cpf,email:email,phone:phone||undefined}
    })
  })
  .then(function(r){return r.json().then(function(d){return{ok:r.ok,d:d};});})
  .then(function(res){
    btn.disabled=false;
    btn.classList.remove('loading');
    if(!res.ok){
      alert('Erro ao criar cobrança: '+(res.d.error||'Tente novamente'));
      return;
    }
    var data=res.d;
    closeCheckout();
    showPixModal(data.pix_code,data.total||'');
  })
  .catch(function(e){
    btn.disabled=false;
    btn.classList.remove('loading');
    alert('Falha de conexão. Verifique sua internet e tente novamente.');
  });
}

function showPixModal(pixCode,total){
  // exibe total
  if(total) document.getElementById('pix-total-val').textContent='R$ '+parseFloat(total).toFixed(2).replace('.',',');

  // renderiza QR code usando qrcode.js (carregado do CDN)
  var qrDiv=document.getElementById('pix-qr-container');
  qrDiv.innerHTML='';
  if(typeof QRCode!=='undefined'){
    new QRCode(qrDiv,{text:pixCode,width:194,height:194,correctLevel:QRCode.CorrectLevel.M});
  } else {
    // fallback: mostra texto se QRCode não carregou
    qrDiv.innerHTML='<p style="font-size:9px;word-break:break-all;padding:8px;color:#555;">'+pixCode+'</p>';
  }

  // preenche o campo copia-e-cola
  var codeInput=document.getElementById('pix-code-input');
  if(codeInput) codeInput.value=pixCode;

  // abre modal PIX
  document.getElementById('pix-overlay').classList.add('open');
  document.body.style.overflow='hidden';
}

function copyPixCode(){
  var inp=document.getElementById('pix-code-input');
  if(!inp) return;
  inp.select();
  inp.setSelectionRange(0,99999);
  var btn=document.getElementById('pix-copy-btn');
  if(navigator.clipboard){
    navigator.clipboard.writeText(inp.value).then(function(){
      btn.textContent='✓ Copiado!';
      btn.classList.add('copied');
      setTimeout(function(){btn.textContent='Copiar';btn.classList.remove('copied');},2500);
    });
  } else {
    try{document.execCommand('copy');}catch(e){}
    btn.textContent='✓ Copiado!';
    setTimeout(function(){btn.textContent='Copiar';},2500);
  }
}

// ── MODAL ─────────────────────────────────────────────────────────────────────
function setModalColor(id, idx){
  var modalEl=document.getElementById('modal-'+id);
  var info=CATALOG[id];
  if(!modalEl||!info) return;
  // ativa swatch
  var modalSwatches=modalEl.querySelectorAll('.modal-colors .swatch');
  modalSwatches.forEach(function(s,i){s.classList.toggle('swatch-active',i===idx);});
  // troca imagem principal via CATALOG (evita getAttribute de atributo enorme)
  var src=info.imgs&&info.imgs[idx]?info.imgs[idx]:null;
  var mainImg=document.getElementById('mimg-'+id);
  if(mainImg&&src){ mainImg.src=src; mainImg.classList.add('media-swap'); setTimeout(function(){mainImg.classList.remove('media-swap');},260); }
  // atualiza o poster da miniatura de vídeo pra cor atual
  var tvbg=document.getElementById('mtvbg-'+id);
  if(tvbg&&src) tvbg.src=src;
  // trocar cor volta pra visão de FOTO (pausa o vídeo se estava rodando)
  modalShowPhotoView(id);
  // sincroniza thumb de foto ativa (a de vídeo nunca entra aqui)
  var photoThumbs=modalEl.querySelectorAll('.modal-thumb:not(.modal-thumb-video)');
  photoThumbs.forEach(function(t,i){t.classList.toggle('active',i===idx);});
  var vt=modalEl.querySelector('.modal-thumb-video');
  if(vt) vt.classList.remove('active');
}
// esconde o vídeo e volta pra foto na área principal
function modalShowPhotoView(id){
  var media=document.getElementById('mmedia-'+id);
  if(media) media.classList.remove('show-video');
  var v=document.getElementById('mvid-'+id);
  if(v){ try{v.pause(); v.currentTime=0;}catch(e){} }
}
function showModalPhoto(id,src,thumb){
  var mainImg=document.getElementById('mimg-'+id);
  if(mainImg&&src){ mainImg.src=src; mainImg.classList.add('media-swap'); setTimeout(function(){mainImg.classList.remove('media-swap');},260); }
  modalShowPhotoView(id);
  var modalEl=document.getElementById('modal-'+id);
  modalEl.querySelectorAll('.modal-thumb').forEach(function(t){t.classList.remove('active');});
  if(thumb) thumb.classList.add('active');
}
// mostra o vídeo na área principal e roda sozinho (toque no celular ou hover)
function showModalVideo(id,thumb){
  var media=document.getElementById('mmedia-'+id);
  var v=document.getElementById('mvid-'+id);
  if(!media||!v) return;
  if(!v.src&&v.dataset.src){ v.src=v.dataset.src; v.load(); }
  media.classList.add('show-video');
  var p=v.play(); if(p&&p.catch) p.catch(function(){});
  var modalEl=document.getElementById('modal-'+id);
  modalEl.querySelectorAll('.modal-thumb').forEach(function(t){t.classList.remove('active');});
  if(thumb) thumb.classList.add('active');
}
function openModal(id){
  var modalEl=document.getElementById('modal-'+id);
  // sincroniza cor com o card ativo
  var card=document.getElementById('card-'+id);
  var idx=0;
  if(card){
    var activeCardSwatch=card.querySelector('.swatch.swatch-active');
    if(activeCardSwatch) idx=parseInt(activeCardSwatch.dataset.idx)||0;
  }
  setModalColor(id,idx);
  modalEl.classList.add('open');
  document.body.style.overflow='hidden';
}
function closeModal(){
  document.querySelectorAll('.modal.open').forEach(function(m){
    m.classList.remove('open');
    // pausa o vídeo e volta pra foto
    var v=m.querySelector('.modal-media-video');
    if(v){ try{v.pause(); v.currentTime=0;}catch(e){} }
    var media=m.querySelector('.modal-media');
    if(media) media.classList.remove('show-video');
  });
  if(!document.getElementById('cart-drawer').classList.contains('open')) document.body.style.overflow='';
}
function cardSwatch(el,ev){
  ev.stopPropagation();
  var id=el.dataset.card, idx=parseInt(el.dataset.idx);
  var wrap=document.getElementById('card-'+id).querySelector('.card-img-wrap');
  var imgs=wrap.querySelectorAll('.card-img');
  imgs.forEach(function(img,i){img.classList.toggle('card-img-hidden',i!==idx);});
  el.closest('.card-colors').querySelectorAll('.swatch').forEach(function(s){s.classList.remove('swatch-active');});
  el.classList.add('swatch-active');
}
function modalSwatch(el){
  var id=el.getAttribute('data-modal');
  var swatches=el.closest('.modal-colors').querySelectorAll('.swatch');
  var idx=Array.prototype.indexOf.call(swatches,el);
  setModalColor(id,idx);
}
function selectSize(el){
  el.closest('.modal-sizes').querySelectorAll('.size-btn').forEach(function(b){b.classList.remove('size-active');});
  el.classList.add('size-active');
}
function switchImg(imgId,src,thumb){
  document.getElementById(imgId).src=src;
  thumb.closest('.modal-imgs').querySelectorAll('.modal-thumb').forEach(function(t){t.classList.remove('active');});
  thumb.classList.add('active');
}
document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeModal();closeCart();}});

// ── CARD VIDEO HOVER ──────────────────────────────────────────────────────────
function cardVideoPlay(id){
  var v=document.getElementById('vid-'+id);
  if(!v) return;
  // injeta src na primeira vez (evita parse do data URI no load inicial)
  if(!v.src&&v.dataset.src){
    v.src=v.dataset.src;
    v.load();
  }
  v.classList.add('playing');
  var p=v.play();
  if(p&&p.catch) p.catch(function(){});
}
function cardVideoPause(id){
  var v=document.getElementById('vid-'+id);
  if(!v) return;
  v.pause();
  v.currentTime=0;
  v.classList.remove('playing');
}

// ── LEGAL ─────────────────────────────────────────────────────────────────────
function openLegal(id){closeLegal();document.getElementById('legal-'+id).classList.add('open');document.body.style.overflow='hidden';}
function closeLegal(){document.querySelectorAll('.legal-page.open').forEach(function(p){p.classList.remove('open');});document.body.style.overflow='';}

// ── TABS ──────────────────────────────────────────────────────────────────────
(function(){
  var tabs=document.querySelectorAll('.tab');
  var cards=document.querySelectorAll('.card');
  tabs.forEach(function(tab){
    tab.addEventListener('click',function(){
      tabs.forEach(function(t){t.classList.remove('active');});
      tab.classList.add('active');
      var cat=tab.dataset.cat;
      cards.forEach(function(c){c.style.display=(cat==='all'||c.dataset.cat===cat)?'':'none';});
    });
  });
  var cta=document.getElementById('hero-cta');
  if(cta) cta.addEventListener('click',function(){document.getElementById('grid').scrollIntoView({behavior:'smooth'});});
})();

// ── ENTRADA STAGGER DOS CARDS (só no primeiro load) ───────────────────────────
(function(){
  var cards=document.querySelectorAll('.grid .card');
  cards.forEach(function(c,i){
    c.style.animationDelay=(i*70)+'ms';
    c.classList.add('card-enter');
  });
  // remove a classe depois da animação pra não interferir no filtro de tabs
  setTimeout(function(){
    cards.forEach(function(c){c.classList.remove('card-enter');c.style.animationDelay='';});
  }, cards.length*70 + 650);
})();

// ── SUPORTE / CHAT (Atendente Marcos, 10h-18h) ───────────────────────────────
var supportOpen=false, supportStarted=false;
function supInit(){
  var st=document.getElementById('support-status'), stt=document.getElementById('support-status-txt');
  if(st) st.classList.remove('off');
  if(stt) stt.textContent='Seg a Sex · 10h às 18h';
}
function supPush(cls,html){
  var b=document.getElementById('support-body');
  var d=document.createElement('div'); d.className='sup-msg '+cls; d.innerHTML=html;
  b.appendChild(d); b.scrollTop=b.scrollHeight;
}
function openSupport(){ if(!supportOpen) toggleSupport(); }
function toggleSupport(){
  var p=document.getElementById('support-panel');
  supportOpen=!supportOpen;
  p.classList.toggle('open',supportOpen);
  supInit();
  if(supportOpen){
    setTimeout(function(){var i=document.getElementById('support-input'); if(i) i.focus();},100);
    if(!supportStarted){
      supportStarted=true;
      supPush('bot','Olá, seja bem-vindo à Central de Atendimento da Causa Solidária Store. Meu nome é Marcos. Por favor, descreva sua dúvida ou solicitação que irei ajudá-lo.');
    }
  }
}
function sendSupport(){
  var inp=document.getElementById('support-input');
  var txt=(inp.value||'').trim();
  if(!txt) return;
  supPush('user',txt.replace(/</g,'&lt;'));
  inp.value='';
  var espera=20+Math.floor(Math.random()*16); // 20 a 35 min
  var fila=2+Math.floor(Math.random()*6);     // 2 a 7 clientes
  setTimeout(function(){
    supPush('bot','Obrigado pelo seu contato. Sua solicitação foi registrada e encaminhada para a fila de atendimento.');
  }, 600);
  setTimeout(function(){
    supPush('queue','Posição na fila: há '+fila+' cliente(s) à sua frente.<br>Tempo estimado de espera: aproximadamente '+espera+' minutos.<br>Por favor, aguarde — um de nossos atendentes responderá assim que estiver disponível. Agradecemos a compreensão.');
  }, 1400);
}
supInit();

// ── COUNTDOWN DO BANNER (regressivo até a meia-noite, reinicia sozinho) ────────
(function(){
  var h=document.getElementById('cd-h'), m=document.getElementById('cd-m'), s=document.getElementById('cd-s');
  if(!h||!m||!s) return;
  function pad(n){return (n<10?'0':'')+n;}
  function tick(){
    var now=new Date();
    var end=new Date(now.getFullYear(),now.getMonth(),now.getDate(),23,59,59);
    var diff=Math.floor((end-now)/1000);
    if(diff<0) diff=0;
    h.textContent=pad(Math.floor(diff/3600));
    m.textContent=pad(Math.floor((diff%3600)/60));
    s.textContent=pad(diff%60);
  }
  tick();
  setInterval(tick,1000);
})();
"""

LEGAL_PORQUE = """
  <div class="legal-page" id="legal-porque">
    <div class="legal-inner">
      <button class="legal-back" onclick="closeLegal()">← Voltar à loja</button>
      <h1>Por que tão barato?</h1>
      <p class="legal-date">Transparência total com nossos clientes.</p>
      <p>A <strong>Causa Solidária Store</strong> consegue preços muito abaixo do mercado por uma razão simples: <strong>importamos diretamente das fábricas</strong>, sem intermediários, sem atacadistas, sem franquias.</p>
      <h2>Queima de estoque — últimas unidades</h2>
      <p>O estoque atual que você vê no site são as <strong>últimas peças do nosso lote mais recente</strong>. Estamos encerrando esse ciclo de importação para trazer um novo pedido com produtos atualizados. Para não segurar mercadoria em galpão, estamos vendendo o que resta com desconto ainda maior. Quando acabar, não haverá reposição imediata dessas versões — próxima rodada tem data incerta.</p>
      <h2>Como funciona</h2>
      <p>Nossos produtos são adquiridos em grandes lotes diretamente de fabricantes na Ásia, principalmente China e Taiwan, que produzem para marcas internacionais. Compramos o excedente de produção e estoque de fim de temporada desses fabricantes, o que nos permite repassar economias de até 70% ao consumidor final.</p>
      <h2>Qualidade não é sacrificada</h2>
      <p>Todos os produtos passam por inspeção antes do envio e após chegada no Brasil. Trabalhamos apenas com fábricas certificadas que atendem padrões militares e esportivos reconhecidos. Oxford 1000D, Vibram, YKK — são componentes reais, não imitações.</p>
      <h2>O propósito solidário</h2>
      <p>Parte do lucro de cada venda é destinada a causas sociais de apoio a moradores em situação de rua. Acreditamos que equipamento de qualidade não deveria ser privilégio de quem tem muito dinheiro — e que quem compra bem pode ajudar quem não tem nada.</p>
      <h2>Transparência é nosso compromisso</h2>
      <p>Nunca enganamos sobre origem, material ou especificações. Se um produto tiver qualquer diferença em relação ao descrito, fazemos a troca ou reembolso integral — sem burocracia.</p>
    </div>
  </div>
"""

LEGAL_CUPONS = """
  <div class="legal-page" id="legal-cupons">
    <div class="legal-inner">
      <button class="legal-back" onclick="closeLegal()">← Voltar à loja</button>
      <h1>🎟️ Cupons de Desconto</h1>
      <p class="legal-date">Aproveite enquanto durar a queima de estoque.</p>
      <div class="coupon-card">
        <div class="coupon-card-left">
          <span class="coupon-card-off">10%</span>
          <span class="coupon-card-off-sub">OFF</span>
        </div>
        <div class="coupon-card-mid">
          <div class="coupon-card-code">DESCONTO10</div>
          <div class="coupon-card-desc">10% de desconto no valor total da sua compra. Válido para todos os produtos do site, inclusive os que já estão em promoção.</div>
          <div class="coupon-card-how">Como usar: adicione os produtos ao carrinho, digite <strong>DESCONTO10</strong> no campo de cupom e toque em <strong>Aplicar</strong>. O desconto entra no total na hora.</div>
        </div>
      </div>
      <h2>Regras</h2>
      <p>Um cupom por compra. O desconto é aplicado sobre o valor total do carrinho no momento da finalização. Oferta por tempo limitado, enquanto durar o estoque.</p>
    </div>
  </div>
"""

LEGAL_TROCA = """
  <div class="legal-page" id="legal-troca">
    <div class="legal-inner">
      <button class="legal-back" onclick="closeLegal()">← Voltar à loja</button>
      <h1>Política de Troca e Devolução</h1>
      <p class="legal-date">Vigente desde 01/01/2024</p>
      <h2>Prazo para troca</h2>
      <p>O cliente tem até <strong>30 dias corridos</strong> a partir do recebimento do produto para solicitar troca ou devolução, conforme o Código de Defesa do Consumidor (Art. 49).</p>
      <h2>Motivos aceitos sem custo</h2>
      <ul>
        <li>Produto com defeito de fabricação</li>
        <li>Produto diferente do pedido (cor, tamanho, modelo)</li>
        <li>Produto danificado no transporte</li>
        <li>Produto que não corresponde à descrição do site</li>
      </ul>
      <h2>Reembolso</h2>
      <p>Após recebermos o produto e confirmarmos sua condição, o reembolso é realizado em até <strong>10 dias úteis</strong> pelo mesmo meio de pagamento utilizado.</p>
    </div>
  </div>
"""

LEGAL_FRETE = """
  <div class="legal-page" id="legal-frete">
    <div class="legal-inner">
      <button class="legal-back" onclick="closeLegal()">← Voltar à loja</button>
      <h1>Frete e Entrega</h1>
      <p class="legal-date">Vigente desde 01/01/2024</p>
      <h2>Frete grátis para todo o Brasil</h2>
      <p>Oferecemos <strong>frete grátis para todo o território nacional</strong>, sem valor mínimo de compra. Sim, isso inclui estados do Norte e Nordeste.</p>
      <h2>Prazos estimados</h2>
      <ul>
        <li>Sudeste e Sul: 15 a 25 dias úteis</li>
        <li>Centro-Oeste e Nordeste: 20 a 35 dias úteis</li>
        <li>Norte e regiões remotas: 30 a 50 dias úteis</li>
      </ul>
      <p>Os prazos são estimativas desde a confirmação do pagamento. Prazos podem variar em feriados e períodos de alta demanda.</p>
      <h2>Rastreamento</h2>
      <p>Assim que seu pedido for despachado, você receberá o código de rastreamento por e-mail. Use-o no site dos Correios para acompanhar a entrega em tempo real.</p>
      <h2>Produtos não entregues</h2>
      <p>Se o produto não for entregue no prazo máximo, entre em contato conosco. Faremos o reenvio sem custo adicional ou reembolso integral a sua escolha.</p>
      <h2>Alfândega</h2>
      <p>Produtos importados podem ser retidos na alfândega. Nesse caso, o prazo pode ser estendido em até 15 dias adicionais. Não cobramos taxas extras — assumimos o custo de desembaraço aduaneiro.</p>
    </div>
  </div>
"""

LEGAL_PRIVACIDADE = """
  <div class="legal-page" id="legal-privacidade">
    <div class="legal-inner">
      <button class="legal-back" onclick="closeLegal()">← Voltar à loja</button>
      <h1>Política de Privacidade</h1>
      <p class="legal-date">Última atualização: 27/11/2024 · Conforme a LGPD (Lei 13.709/2018)</p>
      <h2>Dados que coletamos</h2>
      <p>Coletamos apenas os dados necessários para processar seu pedido: nome, endereço de entrega, e-mail e dados de pagamento (processados de forma segura por parceiros certificados).</p>
      <h2>Como usamos seus dados</h2>
      <ul>
        <li>Processamento e entrega do pedido</li>
        <li>Comunicação sobre o status da compra</li>
        <li>Atendimento ao cliente</li>
        <li>Melhoria dos nossos produtos e serviços</li>
      </ul>
      <h2>Compartilhamento</h2>
      <p>Seus dados <strong>nunca são vendidos</strong>. Compartilhamos apenas com parceiros de logística (para entrega) e processadores de pagamento, que seguem as mesmas práticas de privacidade.</p>
      <h2>Segurança</h2>
      <p>Utilizamos criptografia SSL/TLS em toda comunicação. Dados de cartão nunca são armazenados em nossos servidores — são processados diretamente pelas operadoras.</p>
      <h2>Cookies</h2>
      <p>Usamos cookies apenas para funcionalidade básica do site. Não rastreamos comportamento de navegação nem usamos pixels de publicidade de terceiros.</p>
    </div>
  </div>
"""

LEGAL_TERMOS = """
  <div class="legal-page" id="legal-termos">
    <div class="legal-inner">
      <button class="legal-back" onclick="closeLegal()">← Voltar à loja</button>
      <h1>Termos de Uso</h1>
      <p class="legal-date">Última atualização: 27/11/2024</p>
      <h2>Aceitação</h2>
      <p>Ao acessar e usar este site, você concorda com estes Termos de Uso. Se não concordar, não utilize o site.</p>
      <h2>Produtos e disponibilidade</h2>
      <p>Trabalhamos com estoques limitados de produtos importados. Reservamo-nos o direito de cancelar pedidos em caso de esgotamento de estoque, com reembolso integral.</p>
      <h2>Preços</h2>
      <p>Os preços podem ser alterados sem aviso prévio. O preço válido é o do momento da finalização do pedido. Erros de digitação ou sistema são corrigidos antes da confirmação.</p>
      <h2>Propriedade intelectual</h2>
      <p>Todo o conteúdo deste site (textos, imagens, layout) é propriedade da Causa Solidária Store. É proibida a reprodução sem autorização expressa.</p>
      <h2>Limitação de responsabilidade</h2>
      <p>Não nos responsabilizamos por danos indiretos decorrentes do uso inadequado dos produtos. Nossas responsabilidades são limitadas ao valor do pedido.</p>
      <h2>Foro</h2>
      <p>Fica eleito o foro da comarca de Curitiba/PR para dirimir quaisquer controvérsias decorrentes destes termos.</p>
      <h2>Contato</h2>
      <p>Dúvidas e suporte: use o chat de atendimento no canto da tela, com o <strong>Atendente Marcos</strong>. Horário: segunda a sexta, das <strong>10h às 18h</strong>.</p>
      <p>Endereço: Av. das Araucárias, 1420 — Sala 8, Centro, Curitiba/PR · CEP 80010-000.</p>
    </div>
  </div>
"""

HTML = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Causa Solidária Store — Tático e Pesca Direto da Fábrica</title>
<meta name="description" content="Equipamentos táticos e de pesca importados direto da fábrica. Preços até 70% abaixo do mercado. Frete grátis para todo o Brasil."/>
<style>{CSS}</style>
</head>
<body>

<header class="topbar">
  <div class="topbar-inner">
    <a class="logo" href="#" onclick="window.scrollTo({{top:0,behavior:'smooth'}});return false;" style="text-decoration:none;">
      Causa <em>Solidária</em> Store
      <small>Importado direto · Preço de fábrica</small>
    </a>
    <nav class="topbar-nav">
      <a onclick="openLegal('cupons')" href="javascript:void(0)">🎟️ Cupons</a>
      <a onclick="openLegal('porque')" href="javascript:void(0)">Por que tão barato?</a>
      <a onclick="openLegal('troca')" href="javascript:void(0)">Trocas</a>
      <a onclick="openLegal('frete')" href="javascript:void(0)">Frete</a>
      <a onclick="openLegal('termos')" href="javascript:void(0)">Termos</a>
    </nav>
    <div class="topbar-right">
      📦 Rastreio por e-mail<br>🔒 Pagamento seguro
    </div>
  </div>
</header>

<!-- OFFER TICKER -->
<div class="offer-ticker" aria-hidden="true">
  <div class="offer-ticker-inner">
    <span class="offer-tick-item">🔥 ATÉ 65% OFF <span class="sep">★</span></span>
    <span class="offer-tick-item">🚚 FRETE GRÁTIS BRASIL INTEIRO <span class="sep">★</span></span>
    <span class="offer-tick-item">⚡ BLACK FRIDAY — ESTOQUE LIMITADO <span class="sep">★</span></span>
    <span class="offer-tick-item">🛡️ MATERIAL MILITAR GENUÍNO <span class="sep">★</span></span>
    <span class="offer-tick-item">🔒 PAGAMENTO 100% SEGURO <span class="sep">★</span></span>
    <span class="offer-tick-item">🏭 DIRETO DA FÁBRICA <span class="sep">★</span></span>
    <!-- duplicate for seamless loop -->
    <span class="offer-tick-item">🔥 ATÉ 65% OFF <span class="sep">★</span></span>
    <span class="offer-tick-item">🚚 FRETE GRÁTIS BRASIL INTEIRO <span class="sep">★</span></span>
    <span class="offer-tick-item">⚡ BLACK FRIDAY — ESTOQUE LIMITADO <span class="sep">★</span></span>
    <span class="offer-tick-item">🛡️ MATERIAL MILITAR GENUÍNO <span class="sep">★</span></span>
    <span class="offer-tick-item">🔒 PAGAMENTO 100% SEGURO <span class="sep">★</span></span>
    <span class="offer-tick-item">🏭 DIRETO DA FÁBRICA <span class="sep">★</span></span>
  </div>
</div>

<div class="annbar">
  🚚 Frete grátis para todo o Brasil · Sem mínimo de compra ·
  <a onclick="openLegal('frete')" href="javascript:void(0)">Ver detalhes</a>
</div>

<!-- STOCK BANNER -->
<div class="stock-banner">
  <div class="stock-banner-inner">
    <span class="stock-badge">⚡ ESTOQUE LIMITADO</span>
    <div>
      <div class="stock-text">BLACK FRIDAY — ATÉ <em>65% OFF</em></div>
      <div class="stock-sub">Oferta válida enquanto durar o estoque · Frete grátis incluso</div>
    </div>
    <span class="stock-badge">🔥 PRONTO PRA BLACK</span>
  </div>
</div>

<!-- KIT COMBO BANNER (topo) -->
<section class="kit-bar">
  <div class="kit-bar-inner">
    <div class="kit-bar-left">
      <span class="kit-bar-tag">🔥 Combo Queima de Estoque</span>
      <div class="kit-bar-combo">
        <span class="kit-chip">Calça Tática</span>
        <span class="kit-op">+</span>
        <span class="kit-chip">Jaqueta Softshell</span>
        <span class="kit-op">+</span>
        <span class="kit-chip">Bota Desert</span>
      </div>
    </div>
    <div class="kit-bar-right">
      <div class="kit-prices">
        <span class="kit-sep-price">Separado R$&nbsp;199,30</span>
        <span class="kit-kit-price">Kit R$&nbsp;149,90</span>
        <span class="kit-save">Economize R$&nbsp;49,40</span>
      </div>
      <button class="kit-btn" onclick="addKitToCart()">Quero o kit →</button>
    </div>
  </div>
</section>

<section class="hero">
  <div class="hero-eyebrow">Causa Solidária Store</div>
  <h1>Equipamento Tático<br><em>de Fábrica para Você</em></h1>
  <p class="hero-copy">
    Importamos direto das fábricas que produzem para grandes marcas.<br>
    <strong>Sem atravessador. Sem loja física. Economia real para quem realmente usa.</strong>
  </p>
  <button class="hero-cta" id="hero-cta">Ver Produtos ↓</button>
  <div class="hero-pills">
    <div class="pill">🛡️ Tecido <strong>Oxford 1000D</strong> resistente a rasgos</div>
    <div class="pill">🎣 Proteção solar <strong>UPF 50+</strong> comprovada</div>
    <div class="pill">👟 Sola <strong>Vibram</strong> antiderrapante original</div>
    <div class="pill">🔗 Zíper <strong>YKK</strong> certificado militar</div>
  </div>
  <div class="hero-trust">
    <span>🚚 <b>Frete grátis</b> para todo o Brasil</span>
    <span>↩️ <b>30 dias</b> para troca</span>
    <span>🔒 <b>Pagamento</b> 100% seguro</span>
    <span>🏭 Direto <b>da fábrica</b></span>
  </div>
</section>

<!-- MEGA BANNER ANIMADO -->
<section class="promo-wrap">
  <div class="promo-banner">
    <div class="promo-bg"></div>
    <div class="promo-rays"></div>
    <div class="promo-shine"></div>
    <div class="promo-content">
      <div class="promo-left">
        <span class="promo-flash">⚡ Queima de Estoque</span>
        <h2 class="promo-title">BLACK <span>FRIDAY</span></h2>
        <p class="promo-sub">Até <strong>65%&nbsp;OFF</strong> em toda a loja — últimas unidades</p>
      </div>
      <div class="promo-right">
        <span class="promo-cd-label">⏳ A oferta acaba em</span>
        <div class="promo-timer" id="promo-timer">
          <div class="cd-box"><span id="cd-h">00</span><small>horas</small></div>
          <span class="cd-colon">:</span>
          <div class="cd-box"><span id="cd-m">00</span><small>min</small></div>
          <span class="cd-colon">:</span>
          <div class="cd-box"><span id="cd-s">00</span><small>seg</small></div>
        </div>
        <button class="promo-cta" onclick="document.getElementById('grid').scrollIntoView({{behavior:'smooth'}})">Garantir o meu agora →</button>
      </div>
    </div>
  </div>
</section>

<main class="section">
  <h2 class="section-head">Produtos em Destaque</h2>
  <div class="tabs">
    <button class="tab active" data-cat="all">Todos</button>
    <button class="tab" data-cat="mochilas">Mochilas</button>
    <button class="tab" data-cat="calcados">Calçados</button>
    <button class="tab" data-cat="roupas">Roupas</button>
    <button class="tab" data-cat="camping">Camping</button>
    <button class="tab" data-cat="acessorios">Acessórios</button>
  </div>
  <div class="grid" id="grid">
{cards_html}
  </div>
</main>

<section class="porque" id="sobre">
  <div class="porque-inner">
    <div class="porque-grid">
      <div>
        <h2>Por que tão<br><em>barato?</em></h2>
        <p>A <strong>Causa Solidária Store</strong> nasceu de uma ideia simples: equipamento de qualidade militar não deveria custar uma fortuna. Importamos diretamente das fábricas que fornecem para as grandes marcas — sem atravessadores, sem custo de loja física, sem markup absurdo.</p>
        <p><strong>Os produtos que você está vendo agora são os últimos do nosso estoque atual.</strong> Chegamos ao fim do lote que importamos — são as peças que sobraram, e estamos queimando o estoque para renovar com um novo pedido. Isso explica os preços ainda mais baixos do que o normal: preferimos vender rápido e bem do que segurar em galpão.</p>
        <p>Parte do lucro de cada venda é destinada a causas sociais de apoio a moradores em situação de rua. Quando você compra aqui, equipa-se bem <strong>e ainda faz a diferença para quem mais precisa.</strong></p>
        <button class="btn-buy" style="width:auto;padding:12px 24px;font-size:12px;margin-top:8px;" onclick="openLegal('porque')">Leia a história completa →</button>
      </div>
      <div class="porque-items">
        <div class="porque-item">
          <h4>🏭 Direto da fábrica</h4>
          <p>Compramos excedente de produção diretamente dos fabricantes que atendem marcas internacionais.</p>
        </div>
        <div class="porque-item">
          <h4>📦 Queima de estoque</h4>
          <p>São as últimas unidades do lote atual. Estoque não renovado custa dinheiro parado — repassamos a economia pra você.</p>
        </div>
        <div class="porque-item">
          <h4>⚡ Estoque esgota rápido</h4>
          <p>Quando acabar, pode não ter mais. Não trabalhamos com reposição imediata — cada lote é único.</p>
        </div>
        <div class="porque-item">
          <h4>❤️ Propósito solidário</h4>
          <p>Parte do lucro vai para causas sociais de apoio a moradores em situação de rua. Preço justo e consciência limpa.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <h2 class="section-head">Por que confiar em nós</h2>
  <div class="info-blocks">
    <div class="info-block">
      <div class="ib-icon">🚚</div>
      <h4>Frete grátis Brasil</h4>
      <p>Entregamos em todo o território nacional sem custo adicional. Sem mínimo de compra.</p>
    </div>
    <div class="info-block">
      <div class="ib-icon">↩️</div>
      <h4>30 dias para trocar</h4>
      <p>Não gostou? Troque ou devolva em até 30 dias. Sem burocracia, sem perguntas.</p>
    </div>
    <div class="info-block">
      <div class="ib-icon">🔒</div>
      <h4>Pagamento seguro</h4>
      <p>SSL 256-bit, processamento por parceiros certificados PCI-DSS. Seus dados protegidos.</p>
    </div>
    <div class="info-block">
      <div class="ib-icon">🏭</div>
      <h4>Material genuíno</h4>
      <p>Oxford 1000D real, Vibram original, YKK certificado. Testamos tudo antes de vender.</p>
    </div>
  </div>
</section>

<footer class="footer">
  <div class="footer-inner">
    <div class="footer-brand">
      <div class="logo">Causa <em>Solidária</em> Store<small>Importado direto · Preço de fábrica</small></div>
      <p>Equipamentos táticos e de pesca importados diretamente das fábricas. Sem intermediários, sem markup absurdo. Qualidade real, preço real.</p>
      <p style="margin-top:14px;font-size:11px;color:#333;">📍 Av. das Araucárias, 1420 — Sala 8, Centro<br>Curitiba/PR · CEP 80010-000<br>💬 Suporte pelo chat: Seg a Sex, 10h às 18h</p>
    </div>
    <div class="footer-col">
      <h5>Institucional</h5>
      <a onclick="openLegal('porque')" href="javascript:void(0)">Por que tão barato?</a>
      <a href="#sobre">Nossa história</a>
      <a href="#grid">Produtos</a>
    </div>
    <div class="footer-col">
      <h5>Atendimento</h5>
      <a onclick="openSupport()" href="javascript:void(0)">Falar com o suporte</a>
      <a onclick="openLegal('troca')" href="javascript:void(0)">Política de Troca</a>
      <a onclick="openLegal('frete')" href="javascript:void(0)">Frete e Entrega</a>
    </div>
    <div class="footer-col">
      <h5>Legal</h5>
      <a onclick="openLegal('privacidade')" href="javascript:void(0)">Política de Privacidade</a>
      <a onclick="openLegal('termos')" href="javascript:void(0)">Termos de Uso</a>
    </div>
  </div>
  <div class="footer-bottom">
    <p>© 2024 <strong>Causa Solidária Store</strong>. Todos os direitos reservados.</p>
    <p>Pagamento seguro · LGPD Conformidade · Frete grátis todo Brasil</p>
  </div>
</footer>

<!-- MODAIS DE PRODUTO -->
{modals_html}

<!-- PÁGINAS LEGAIS -->
{LEGAL_CUPONS}
{LEGAL_PORQUE}
{LEGAL_TROCA}
{LEGAL_FRETE}
{LEGAL_PRIVACIDADE}
{LEGAL_TERMOS}

<!-- CARRINHO DRAWER -->
<div class="cart-overlay" id="cart-overlay" onclick="closeCart()"></div>
<div class="cart-drawer" id="cart-drawer">
  <div class="cart-header">
    <span class="cart-title">Carrinho <span class="cart-title-count" id="cart-title-count">0</span></span>
    <button class="cart-close" onclick="closeCart()" aria-label="Fechar">
      <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M1 1l14 14M15 1L1 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
    </button>
  </div>
  <div class="cart-items" id="cart-items"></div>
  <div class="cart-footer" id="cart-footer" style="display:none">
    <div class="cart-coupon">
      <input type="text" id="coupon-input" class="coupon-input" placeholder="Cupom de desconto" autocomplete="off"/>
      <button class="coupon-btn" onclick="applyCoupon()">Aplicar</button>
    </div>
    <div class="coupon-msg" id="coupon-msg"></div>
    <div class="cart-subtotal-row" id="cart-subtotal-row" style="display:none">
      <span class="cart-subtotal-label">Subtotal</span>
      <span id="cart-subtotal-val">R$&nbsp;0,00</span>
    </div>
    <div class="cart-discount-row" id="cart-discount-row" style="display:none">
      <span id="cart-discount-label">Cupom</span>
      <span id="cart-discount-val">− R$&nbsp;0,00</span>
    </div>
    <div class="cart-total-row">
      <span class="cart-total-label">Total</span>
      <span class="cart-total-val" id="cart-total-val">R$&nbsp;0,00</span>
    </div>
    <button class="btn-buy full" onclick="finalizarCompra()">Finalizar Compra</button>
    <p class="cart-note">🔒 Pagamento seguro &nbsp;·&nbsp; 🚚 Frete grátis acima de R$&nbsp;199</p>
  </div>
</div>

<!-- BOTÃO FLUTUANTE CARRINHO -->
<button class="cart-fab" id="cart-fab" onclick="openCart()" aria-label="Abrir carrinho" style="display:none">
  <svg width="17" height="17" viewBox="0 0 17 17" fill="none" style="flex-shrink:0"><path d="M1 1h2.5l1.6 7.6a1 1 0 00.98.8h6.84a1 1 0 00.97-.76l1.1-4.6H3.5" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.5" cy="14.5" r="1.2" fill="#fff"/><circle cx="12.5" cy="14.5" r="1.2" fill="#fff"/></svg>
  <span class="cart-fab-count" id="cart-fab-count">0</span>
</button>

<!-- SUPORTE / CHAT (acesso discreto pelo rodapé) -->
<div class="support-panel" id="support-panel">
  <div class="support-head">
    <div class="support-head-left">
      <div class="support-avatar">M</div>
      <div>
        <div class="support-name">Atendente Marcos</div>
        <div class="support-status" id="support-status"><span class="support-status-dot"></span><span id="support-status-txt">Online agora</span></div>
      </div>
    </div>
    <button class="support-close" onclick="toggleSupport()" aria-label="Fechar">✕</button>
  </div>
  <div class="support-body" id="support-body"></div>
  <div class="support-input-row">
    <input type="text" id="support-input" class="support-input" placeholder="Digite sua mensagem..." autocomplete="off" onkeydown="if(event.key==='Enter')sendSupport()"/>
    <button class="support-send" onclick="sendSupport()" aria-label="Enviar">➤</button>
  </div>
</div>

<!-- TOAST -->
<div class="cart-toast" id="cart-toast"></div>

<!-- CHECKOUT — modal dados do comprador -->
<div class="checkout-overlay" id="checkout-overlay" onclick="if(event.target===this)closeCheckout()">
  <div class="checkout-box" role="dialog" aria-modal="true" aria-label="Dados para entrega">
    <button class="checkout-close" onclick="closeCheckout()" aria-label="Fechar">✕</button>
    <h3>📦 Finalizar Compra</h3>
    <p class="checkout-sub">Informe seus dados para gerar o PIX</p>
    <div class="checkout-field">
      <label for="checkout-name">Nome completo *</label>
      <input type="text" id="checkout-name" autocomplete="name" placeholder="Seu nome completo" oninput="this.classList.remove('err');document.getElementById('checkout-name-err').classList.remove('show')"/>
      <span class="checkout-err" id="checkout-name-err"></span>
    </div>
    <div class="checkout-field">
      <label for="checkout-cpf">CPF *</label>
      <input type="text" id="checkout-cpf" inputmode="numeric" autocomplete="off" placeholder="000.000.000-00" oninput="this.classList.remove('err');document.getElementById('checkout-cpf-err').classList.remove('show')"/>
      <span class="checkout-err" id="checkout-cpf-err"></span>
    </div>
    <div class="checkout-field">
      <label for="checkout-email">E-mail *</label>
      <input type="email" id="checkout-email" autocomplete="email" placeholder="seu@email.com" oninput="this.classList.remove('err');document.getElementById('checkout-email-err').classList.remove('show')"/>
      <span class="checkout-err" id="checkout-email-err"></span>
    </div>
    <div class="checkout-field">
      <label for="checkout-phone">WhatsApp (opcional)</label>
      <input type="text" id="checkout-phone" inputmode="tel" autocomplete="tel" placeholder="(00) 00000-0000" oninput="this.classList.remove('err');document.getElementById('checkout-phone-err').classList.remove('show')"/>
      <span class="checkout-err" id="checkout-phone-err"></span>
    </div>
    <div class="checkout-total-row">
      <span class="checkout-total-label">Total a pagar</span>
      <span class="checkout-total-val" id="checkout-total-val">R$&nbsp;0,00</span>
    </div>
    <button class="checkout-btn" id="checkout-submit" onclick="submitCheckout()">
      <span class="spinner"></span>
      <span class="btn-label">🔑 Gerar PIX</span>
    </button>
    <p style="font-size:10px;color:#bbb;text-align:center;margin-top:10px;">🔒 Pagamento seguro via Pix · Dados criptografados</p>
  </div>
</div>

<!-- CHECKOUT — modal PIX -->
<div class="pix-overlay" id="pix-overlay" onclick="if(event.target===this)closePix()">
  <div class="pix-box" role="dialog" aria-modal="true" aria-label="Pagamento PIX">
    <div class="pix-logo">🟢</div>
    <h3>Pague com PIX</h3>
    <p class="pix-sub">Escaneie o QR code ou copie o código abaixo</p>
    <div class="pix-qr">
      <div id="pix-qr-container" style="width:194px;height:194px;display:flex;align-items:center;justify-content:center;"></div>
    </div>
    <p class="pix-total" id="pix-total-val">R$&nbsp;0,00</p>
    <p class="pix-info">Após o pagamento, você receberá o código de rastreio por e-mail em até 5 minutos.</p>
    <p class="pix-code-label">Código PIX copia e cola</p>
    <div class="pix-code-wrap">
      <input type="text" class="pix-code-input" id="pix-code-input" readonly/>
      <button class="pix-copy-btn" id="pix-copy-btn" onclick="copyPixCode()">Copiar</button>
    </div>
    <div class="pix-steps">
      <p>Como pagar</p>
      <ol>
        <li>Abra o app do seu banco</li>
        <li>Escolha pagar com <strong>PIX</strong></li>
        <li>Escaneie o QR code ou cole o código</li>
        <li>Confirme o valor e finalize</li>
      </ol>
    </div>
    <button class="pix-close-btn" onclick="closePix()">Fechar</button>
  </div>
</div>

<!-- QR Code library -->
<script src="https://cdn.jsdelivr.net/npm/qrcodejs@1.0.0/qrcode.min.js" crossorigin="anonymous"></script>

<script>{JS}</script>
</body>
</html>"""

out = '/home/claude/causasolidaria/preview_v7.html'
open(out,'w',encoding='utf-8').write(HTML)
sz = os.path.getsize(out)
print(f'OK: {out}')
print(f'Tamanho: {sz//1024} KB ({sz//1024//1024} MB aprox)')
nc = HTML.count('class="card"')
nm = HTML.count('class="modal"')
print(f'Cards: {nc}')
print(f'Modais: {nm}')
