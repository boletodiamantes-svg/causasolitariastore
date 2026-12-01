#!/usr/bin/env python3
"""
Aplica as mudanças do AmplopPay no index.html local.
Roda em: C:\Users\aerri\Desktop\causasolidaria\causasolidaria\
Comando: python apply_changes.py
"""
import re, shutil, os, sys

TARGET = os.path.join(os.path.dirname(__file__), 'index.html')
if not os.path.exists(TARGET):
    print(f"ERRO: index.html nao encontrado em {TARGET}")
    sys.exit(1)

with open(TARGET, 'r', encoding='utf-8') as f:
    content = f.read()

backup = TARGET + '.bak'
shutil.copy2(TARGET, backup)
print(f"Backup salvo em: {backup}")

changed = False

# ── 1. Substituir submitCard (SyncPay) pela versão AmplopPay ──────────────────
OLD_SUBMIT = 'async function submitCard()'
if OLD_SUBMIT not in content:
    OLD_SUBMIT = 'function submitCard()'

if OLD_SUBMIT in content:
    start = content.find(OLD_SUBMIT)
    depth = 0
    i = start
    while i < len(content):
        if content[i] == '{':
            depth += 1
        elif content[i] == '}':
            depth -= 1
            if depth == 0:
                end = i + 1
                break
        i += 1

    NEW_SUBMIT = r"""async function submitCard(){
  var err=ckValidateBuyer()||ckValidateAddress()||ckValidateCard();
  if(err){ ckShowErr(err); return; }
  ckShowErr('');
  var btn=document.getElementById('ck-submit-card');
  btn.disabled=true; btn.textContent='Processando\u2026';

  var num=document.getElementById('ck-card-num').value.replace(/\D/g,'');
  var holder=document.getElementById('ck-card-holder').value.trim();
  var expiry=document.getElementById('ck-card-expiry').value.split('/');
  var cvv=document.getElementById('ck-card-cvv').value.replace(/\D/g,'');
  var installments=parseInt(document.getElementById('ck-card-install').value,10)||1;

  try {
    var buyer=Object.assign(ckBuyerData(),{address:ckAddressData()});
    var res=await fetch('/api/amplopay-card',{
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body:JSON.stringify({
        card:{
          number:num,
          holderName:holder,
          expMonth:expiry[0],
          expYear:'20'+expiry[1],
          cvv:cvv
        },
        buyer:buyer,
        cart:cart,
        coupon:couponApplied,
        installments:installments
      })
    });
    var data=await res.json();
    if(!res.ok) throw new Error(data.error||'Erro ao processar pagamento.');

    btn.textContent='\u2705 Pagamento enviado!';
    ckShowErr('');
    document.getElementById('ck-card-form').innerHTML='<p style="text-align:center;color:#1a6b1f;font-weight:700;padding:20px 0">\u2705 Pagamento enviado!<br><span style="font-size:12px;color:#555;font-weight:400">Voc\u00ea receber\u00e1 a confirma\u00e7\u00e3o por e-mail.</span></p>';
    setTimeout(function(){
      closeCheckoutModal();
      cart=[]; couponApplied=null; renderCart(); updateFab();
    },3000);
  } catch(e){
    btn.disabled=false; btn.textContent='\ud83d\udcb3 Pagar com Cart\u00e3o';
    ckShowErr(e.message||'Erro desconhecido.');
  }
}"""

    content = content[:start] + NEW_SUBMIT + content[end:]
    print("OK: submitCard atualizado para AmplopPay")
    changed = True
else:
    print("AVISO: submitCard nao encontrado — pulando")

# ── 2. Adicionar produto teste R$1 no CATALOG ────────────────────────────────
TESTE_KEY = '"teste":'
if TESTE_KEY in content:
    print("OK: produto teste ja existe no CATALOG — nada a fazer")
else:
    # Encontra o fim do CATALOG: padrao ]}}; apos "var CATALOG"
    cat_start = content.find('var CATALOG')
    m = re.search(r'\]\}\};', content[cat_start:])
    if m:
        abs_end = cat_start + m.end()
        insert_pos = abs_end - 3  # antes do primeiro } que fecha o CATALOG
        to_insert = ',"teste":{name:"Produto Teste",price:"R$ 1,00",colornames:["\u00danico"],sizes:["\u00danico"],imgs:[""]}'
        content = content[:insert_pos] + to_insert + content[insert_pos:]
        print("OK: produto teste R$1,00 adicionado ao CATALOG")
        changed = True
    else:
        print("AVISO: fim do CATALOG nao encontrado — pulando")

if changed:
    with open(TARGET, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"\nindex.html salvo. Tamanho: {len(content):,} bytes")
    print("Proximo passo: git add index.html && git commit -m 'feat: AmplopPay card + produto teste' && git push origin main")
else:
    print("\nNenhuma mudanca necessaria.")
