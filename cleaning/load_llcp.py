"""Load the BRFSS 2025 (LLCP) data with codebook labels as column names.

Labels are read from docs/codebook25_llcp-v2-508.html on every run, so the
codebook is the only source of the names.

- A label shared by several variables gets the variable name appended,
  e.g. "Sexual orientation (SOMALE)" and "Sexual orientation (SOFEMALE)".
- Columns that are not in the codebook keep their variable name.

From a notebook in cleaning/:

    from load_llcp import load_llcp, rename_columns

    df = load_llcp()                                      # full .xpt file
    part1 = rename_columns(pd.read_csv("../data/clean/part1.csv"))
"""
import re
import unicodedata
from collections import Counter
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

from split_columns import find_source

ROOT = Path(__file__).resolve().parent.parent
CODEBOOK = ROOT / "docs" / "codebook25_llcp-v2-508.html"

HEADER = re.compile(
    r"Label:\s*(?P<label>.*?)\s*Section\s+Name:.*?SAS\s+Variable\s+Name:\s*(?P<var>\S+)"
)


def _clean(text: str) -> str:
    """Remove the artifacts left by the codebook's PDF-to-HTML conversion."""
    text = text.replace("\u00b4", "'")  # acute accent used as an apostrophe
    text = unicodedata.normalize("NFKC", text)  # ligatures, non-breaking spaces
    text = "".join(c for c in text if unicodedata.category(c) != "Cf")  # zero-width
    return " ".join(text.split())


def read_codebook_labels(codebook: Path = CODEBOOK) -> dict[str, str]:
    """Return {SAS variable name: label} for every variable in the codebook."""
    soup = BeautifulSoup(Path(codebook).read_bytes(), "html.parser")
    labels = {}
    for cell in soup.find_all("td"):
        match = HEADER.search(_clean(cell.get_text(" ")))
        if match:
            labels[match["var"]] = match["label"]
    if not labels:
        raise ValueError(f"No variable labels found in {codebook}")
    return labels


def rename_columns(df: pd.DataFrame, codebook: Path = CODEBOOK) -> pd.DataFrame:
    """Return a copy of df with variable names replaced by codebook labels.

    Works on the full data or any subset of its columns (e.g. part1.csv).
    """
    labels = read_codebook_labels(codebook)
    # Count over the whole codebook so a column gets the same name in any subset.
    counts = Counter(labels.values())
    names = {
        var: label if counts[label] == 1 else f"{label} ({var})"
        for var, label in labels.items()
    }
    return df.rename(columns=names)


def load_llcp(path: Path | None = None, codebook: Path = CODEBOOK) -> pd.DataFrame:
    """Read LLCP2025.xpt and name its columns with the codebook labels.

    path defaults to LLCP2025.xpt in data/raw/ or data/.
    """
    df = pd.read_sas(path or find_source())
    return rename_columns(df, codebook)
