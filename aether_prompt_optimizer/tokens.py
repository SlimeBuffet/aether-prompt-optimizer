"""Estimasi token tanpa dependensi eksternal.

Heuristik hibrida karakter/kata. Bukan tokenizer model tertentu;
berguna untuk perbandingan relatif (kompresi, biaya, cache).
"""
from __future__ import annotations
import re

_WORD = re.compile(r"\S+")

def estimate_tokens(text: str) -> int:
    if not text:
        return 0
    words = len(_WORD.findall(text))
    chars = len(text)
    # ~4 char/token untuk prosa Inggris, lebih padat untuk kode/angka.
    by_char = chars / 4.0
    by_word = words * 1.33
    return max(1, round((by_char + by_word) / 2))

def tokenize_words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+", text.lower())
