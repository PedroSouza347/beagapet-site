"""
Robô do Instagram da Beagá Pet.

Busca os posts mais recentes da conta (API do Instagram com login do Instagram),
baixa as fotos para fotos/instagram/ e gera fotos/instagram.json, que a galeria
"Quem já é da casa" usa para montar as fotos do dia.

Variáveis de ambiente:
  IG_TOKEN      token de acesso de longa duração da conta @beagapet (obrigatório)
  IG_QTD        quantas fotos manter (padrão: 12)
  IG_TIPOS      tipos de post aceitos (padrão: IMAGE,CAROUSEL_ALBUM,VIDEO)
  IG_HASHTAG    se preenchido (ex.: #nosite), só usa posts com essa hashtag na legenda
  IG_EXCLUIR    palavras separadas por vírgula; posts com elas na legenda são pulados
                (padrão: palavras de promoção/aviso, veja EXCLUIR_PADRAO)
  GITHUB_OUTPUT (definido pelo GitHub Actions) recebe novo_token=... quando o token é renovado

Só usa a biblioteca padrão do Python.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://graph.instagram.com"
RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "fotos" / "instagram"
ARQ_JSON = RAIZ / "fotos" / "instagram.json"

# Posts com essas palavras na legenda costumam ser artes de promoção ou avisos,
# que não ficam bonitos na galeria. Dá para trocar pela variável IG_EXCLUIR.
EXCLUIR_PADRAO = ("black friday,black november,promoção,promocao,promo,desconto,% off,off,cupom,"
                  "sorteio,vagas,feriado,funcionamento,aviso,aniversário,aniversario,trabalhe conosco,vaga")


def tem_palavra(texto, palavras):
    texto = (texto or "").lower()
    return any(re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", texto) for p in palavras)


def obter_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "beagapet-site-bot"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def baixar(url, destino):
    req = urllib.request.Request(url, headers={"User-Agent": "beagapet-site-bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        dados = r.read()
    if len(dados) < 1000:
        raise ValueError("arquivo muito pequeno, provavelmente não é uma imagem")
    destino.write_bytes(dados)


def renovar_token(token):
    """Renova o token (vale 60 dias). Devolve o token novo ou None."""
    url = f"{API}/refresh_access_token?" + urllib.parse.urlencode(
        {"grant_type": "ig_refresh_token", "access_token": token})
    try:
        novo = obter_json(url).get("access_token")
        print("Token renovado por mais 60 dias.")
        return novo
    except Exception as e:  # o token precisa ter pelo menos 24h para ser renovado
        print(f"Aviso: não foi possível renovar o token agora ({e}).")
        return None


def legenda_curta(caption, data):
    """Legenda curta para o selo da foto: primeira frase sem hashtags, ou a data."""
    texto = re.sub(r"[#@]\S+", "", caption or "")
    texto = re.sub(r"\s+", " ", texto).strip()
    frase = re.split(r"(?<=[.!?])\s|\n", texto)[0].strip(" .!?:-")
    if 3 <= len(frase) <= 28:
        return frase
    return "No Instagram · " + data.strftime("%d/%m")


def main():
    token = os.environ.get("IG_TOKEN", "").strip()
    if not token:
        print("IG_TOKEN não configurado: o site continua com as fotos atuais.")
        return 0

    qtd = int(os.environ.get("IG_QTD") or 12)
    tipos = set((os.environ.get("IG_TIPOS") or "IMAGE,CAROUSEL_ALBUM,VIDEO").upper().split(","))
    hashtag = (os.environ.get("IG_HASHTAG") or "").strip().lower()
    excluir = [p.strip().lower() for p in (os.environ.get("IG_EXCLUIR") or EXCLUIR_PADRAO).split(",") if p.strip()]

    campos = "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp"
    url = f"{API}/me/media?" + urllib.parse.urlencode(
        {"fields": campos, "limit": 50, "access_token": token})
    try:
        posts = obter_json(url).get("data", [])
    except urllib.error.HTTPError as e:
        corpo = e.read().decode("utf-8", "replace")[:300]
        print(f"Erro ao acessar o Instagram ({e.code}): {corpo}")
        print("Verifique se o token IG_TOKEN ainda é válido.")
        return 1

    escolhidos = []
    for p in posts:
        if p.get("media_type") not in tipos:
            continue
        if hashtag and hashtag not in (p.get("caption") or "").lower():
            continue
        if not hashtag and tem_palavra(p.get("caption"), excluir):
            print(f"Pulando post de promoção/aviso: {p.get('permalink')}")
            continue
        imagem = p.get("thumbnail_url") if p.get("media_type") == "VIDEO" else p.get("media_url")
        if not imagem:
            continue
        escolhidos.append((p, imagem))
        if len(escolhidos) >= qtd:
            break

    if not escolhidos:
        print("Nenhum post encontrado com os filtros atuais; nada foi alterado.")
        return 0

    PASTA.mkdir(parents=True, exist_ok=True)
    itens, mantidos = [], set()
    for p, imagem in escolhidos:
        nome = f"{p['id']}.jpg"
        destino = PASTA / nome
        if not destino.exists():
            try:
                baixar(imagem, destino)
                print(f"Baixada: {nome}")
            except Exception as e:
                print(f"Pulando {p['id']}: {e}")
                continue
        mantidos.add(nome)
        data = datetime.fromisoformat(p["timestamp"].replace("+0000", "+00:00"))
        caption = (p.get("caption") or "").strip()
        itens.append({
            "src": f"fotos/instagram/{nome}",
            "leg": legenda_curta(caption, data),
            "alt": (re.sub(r"\s+", " ", caption)[:140] or "Foto do Instagram da Beagá Pet"),
            "link": p.get("permalink", "https://www.instagram.com/beagapet/"),
            "data": data.date().isoformat(),
        })

    # Remove fotos antigas que saíram da lista
    for arq in PASTA.glob("*.jpg"):
        if arq.name not in mantidos:
            arq.unlink()
            print(f"Removida: {arq.name}")

    ARQ_JSON.write_text(json.dumps({"atualizado": datetime.now(timezone.utc).isoformat(timespec="seconds"), "fotos": itens},
                                   ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(itens)} fotos do Instagram salvas em fotos/instagram.json")

    novo = renovar_token(token)
    saida = os.environ.get("GITHUB_OUTPUT")
    if novo and novo != token and saida:
        print(f"::add-mask::{novo}")
        with open(saida, "a", encoding="utf-8") as f:
            f.write(f"novo_token={novo}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
