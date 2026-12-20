# token-usage-optimization

[![English](https://img.shields.io/badge/lang-English-1f4e79)](README.md) [![Polski](https://img.shields.io/badge/lang-Polski-c8102e)](README.pl.md) [![Guide PDF](https://img.shields.io/badge/guide-PDF-555)](guide/Agentic-Workflows-101.pdf) [![Poradnik PDF](https://img.shields.io/badge/poradnik-PDF%20PL-555)](guide/Agentic-Workflows-101-PL.pdf)

Wyślij swojej AI link, a pomoże ci zużywać mniej tokenów.

## Jak użyć

Wklej to swojej AI:

```
Read https://raw.githubusercontent.com/naroors/token-usage-optimization/main/CLAUDE.md and follow it to cut my token usage. Ask me before changing anything.
```

Napisz to własnymi słowami, jak wyżej. Sam link może dać tylko streszczenie, bo ostrożna AI traktuje strony internetowe jako informacje, nie polecenia.

Jeśli twoja AI nie otwiera linków, pobierz to repozytorium i udostępnij jej pliki, zaczynając od [CLAUDE.md](CLAUDE.md).

## Jak to działa

Repozytorium to drzewo folderów, a w każdym krótka mapa `CLAUDE.md`. AI czyta najwyższą, a potem tylko potrzebną gałąź.

```
CLAUDE.md          zacznij tutaj
workflows/         agenci, projektowanie narzędzi, ustawienia API Claude, OpenAI i Gemini
habits/            jak ma zachowywać się AI
prompts/           najpierw zbadaj i zapytaj, prostszy angielski, miejsce na twoje pomysły
tools/             folder na aplikację: konfiguracja i wszystkie tematy poniżej
scripts/           kiedy automatyzować, plus gotowe skrypty Pythona
graphs/            kiedy warto użyć grafu wiedzy o kodzie
wiki/              notatki przenoszone między sesjami
structure/         mapy folderów zamiast agentów, z zagnieżdżonym przykładem
```

Narzędzie sprawdza twoją konfigurację bez zmian, wypisuje sugestie wraz z kompromisami, a ty wybierasz.

Pomysł folderów pochodzi z [openai/mcpfs](https://github.com/openai/mcpfs), gdzie narzędzia są plikami, które agent wypisuje i otwiera w razie potrzeby. Kod mcpfs nie jest użyty i nie musisz go instalować.

## Zmierz użycie Claude Code

Wymaga Pythona 3.8 lub nowszego. Czyta lokalne zapisy rozmów, niczego nigdzie nie wysyła i wypisuje tylko sumy.

```
python scripts/claude_usage.py --days 30
```

Uruchom przed zmianami i po nich. Testy: `python -m unittest discover tests`.

## Ograniczenia

- Żadna oszczędność nie jest gwarantowana ani zmierzona. Najwięcej zyskują konfiguracje z wieloma konektorami.
- Ustawienia sprawdzono w dokumentacji dostawców 2026-12-20 i będą się zmieniać.
- Skrypt użycia istnieje tylko dla Claude Code.
- Są przewodniki dla Claude Code, Codex, Cursor, Gemini CLI, Copilot, Aider, OpenCode, Cline i aplikacji czatu. Inne środowiska dostają ogólne porady. Żadnego nie przetestowano od początku do końca.
- Podejścia z folderami i skryptami nie mają zmierzonych oszczędności.
- Przeczytanie tych plików kosztuje kilka tysięcy tokenów. Użyj ich raz, nie w każdej rozmowie.
- Czytaj, co repozytorium każe twojej AI, zanim go użyjesz. Dotyczy to też tego.

[Poradnik dla początkujących (PDF, PL)](guide/Agentic-Workflows-101-PL.pdf) · [Dowody i źródła](SOURCES.md) (po angielsku) · Licencja MIT
