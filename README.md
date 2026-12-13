# Analiza sekwencji FASTA (`GIT_projekt`)

Projekt bioinformatyczny realizowany w ramach kursu Git/GitHub (Bioinformatyka). Skrypt w Pythonie wczytuje sekwencje nukleotydowe w formacie FASTA, oblicza ich długość oraz procentową zawartość par GC i wykonuje transkrypcję DNA do RNA.

## Struktura projektu

* `data/sequences.fasta` - przykladowe sekwencje wejsciowe w formacie FASTA.
* `scripts/analyze_fasta.py` - skrypt analizujacy sekwencje i generujacy podsumowanie.
* `results/summary.txt` - plik wynikowy z dlugoscia, zawartoscia GC oraz sekwencja RNA.
* `.gitignore` - reguly ignorowania plikow tymczasowych i cache.

## Uruchomienie

W katalogu glownym repozytorium uruchom polecenie `python3 scripts/analyze_fasta.py` (lub `python scripts/analyze_fasta.py`).

## Autor

* Sluchacz: `pd5715`
* Repozytorium: `[https://github.com/pd5715/GIT_projekt](https://github.com/pd5715/GIT_projekt)`
