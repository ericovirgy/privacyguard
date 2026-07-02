"""
hibp.py — Cliente para o "Have I Been Pwned" (HIBP).

Se HIBP_API_KEY estiver definida, faz uma chamada real à API.
Caso contrário, corre em MODO MOCK — devolve dados determinísticos para
demonstração, sem chamadas de rede nem necessidade de chave paga.

Isto mantém o projeto executável por qualquer pessoa que clone o repo.
"""
from __future__ import annotations

import hashlib
import os

import httpx

HIBP_API = "https://haveibeenpwned.com/api/v3/breachedaccount/{account}"

# Base de dados "mock" — se o hash do email cair aqui, simulamos breaches.
_MOCK_BREACHES = {
    "0": ["Adobe (2013)", "LinkedIn (2016)"],
    "1": ["Canva (2019)"],
    "2": ["Dropbox (2012)", "MyFitnessPal (2018)", "Collection1 (2019)"],
}


def _mock_lookup(account: str) -> list[str]:
    """Determinístico: usa o último dígito do hash para escolher um cenário."""
    digest = hashlib.sha1(account.lower().encode()).hexdigest()
    bucket = str(int(digest[-1], 16) % 3)
    return _MOCK_BREACHES.get(bucket, [])


def check_account(account: str) -> tuple[list[str], str]:
    """
    Devolve (lista_de_breaches, fonte).
    fonte é "hibp" (API real) ou "mock" (sem chave).
    """
    api_key = os.getenv("HIBP_API_KEY", "").strip()

    if not api_key:
        return _mock_lookup(account), "mock"

    # Chamada real à API HIBP (requer subscrição paga da chave)
    headers = {"hibp-api-key": api_key, "user-agent": "PrivacyGuard-Portfolio"}
    url = HIBP_API.format(account=account)
    try:
        resp = httpx.get(url, headers=headers, params={"truncateResponse": "true"}, timeout=15)
        if resp.status_code == 404:
            return [], "hibp"              # 404 = sem breaches, é o caso "limpo"
        resp.raise_for_status()
        names = [b.get("Name", "?") for b in resp.json()]
        return names, "hibp"
    except httpx.HTTPError:
        # falha graciosa: cai para mock em vez de rebentar
        return _mock_lookup(account), "mock (fallback)"
