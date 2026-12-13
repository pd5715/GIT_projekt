from pathlib import Path


def parse_fasta(path: Path) -> list[tuple[str, str]]:
    records: list[tuple[str, str]] = []
    header = None
    chunks: list[str] = []

    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header is not None:
                records.append((header, "".join(chunks).upper()))
            header = line[1:].strip()
            chunks = []
        else:
            chunks.append(line)

    if header is not None:
        records.append((header, "".join(chunks).upper()))

    return records


def gc_content(seq: str) -> float:
    if not seq:
        return 0.0
    gc = seq.count("G") + seq.count("C")
    return (gc / len(seq)) * 100.0


def transcribe(seq: str) -> str:
    return seq.replace("T", "U")


def main() -> None:
    input_path = Path("data/sequences.fasta")
    output_path = Path("results/summary.txt")
    records = parse_fasta(input_path)

    lines: list[str] = []
    for header, seq in records:
        lines.append(f"Sekwencja: {header}")
        lines.append(f"  Dlugosc [nt]: {len(seq)}")
        lines.append(f"  Zawartosc GC [%]: {gc_content(seq):.2f}")
        lines.append(f"  RNA (5'->3'): {transcribe(seq)}")
        lines.append("")

    output_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
