#!/usr/bin/env python3
"""Extract text from arXiv PDFs and convert to structured markdown."""

import re
from pathlib import Path

import pdfplumber


# Paper metadata from README
PAPER_CATEGORIES = {
    # Matrix Completion
    "1212.1247": ("Matrix Completion", "Universal Singular Value Thresholding"),
    "2001.05915": ("Matrix Completion", "Adaptive SVT"),
    "1703.05487": ("Matrix Completion", "Accelerated Soft-Impute"),
    # Optimal Transport
    "1711.01851": ("Optimal Transport", "Overrelaxed Sinkhorn-Knopp"),
    "2303.07675": ("Optimal Transport", "Sinkhorn-Flow"),
    "2102.07115": ("Optimal Transport", "Sliced Multi-Marginal OT"),
    # Persistent Homology
    "2410.03889": ("Persistent Homology", "Geospatial Anomaly Detection via TDA"),
    "1512.01700": ("Persistent Homology", "Stabilizing Persistent Homology"),
    "2301.07191": ("Persistent Homology", "Vietoris-Rips Construction"),
    "2412.07805": ("Persistent Homology", "Distilled VR Filtration"),
    "2005.12692": ("Persistent Homology", "Cubical Ripser"),
    # Zigzag Persistence
    "0812.0197": ("Zigzag Persistence", "Zigzag Persistence (Foundational)"),
    "2009.08972": ("Zigzag Persistence", "Hopf Bifurcations Detection"),
    "1608.06039": ("Zigzag Persistence", "Zigzag Cohomology"),
    "1807.05172": ("Zigzag Persistence", "Discrete Morse Theory for Zigzag"),
    # Change Point Detection
    "2210.17312": ("Change Point Detection", "Neural Network CUSUM"),
    "2302.01204": ("Change Point Detection", "Laplacian Change Point"),
    "2007.08369": ("Change Point Detection", "Nonparametric Sequential Detection"),
    "1611.08631": ("Change Point Detection", "Panel Data Double CUSUM"),
    # Quantization
    "2008.05000": ("Quantization", "Degree-Quant for GNNs"),
    "2207.01405": ("Quantization", "I-ViT Integer-only"),
    "1903.05662": ("Quantization", "Straight-Through Estimator"),
    "2112.02880": ("Quantization", "AdaSTE"),
    "1909.13144": ("Quantization", "Additive Powers-of-Two"),
    "1805.02867": ("Quantization", "Online Normalizer for Softmax"),
    # Hyperbolic Embeddings
    "0805.2479": ("Hyperbolic Embeddings", "Greedy Forwarding in Scale-Free Networks"),
    "1806.10254": ("Hyperbolic Embeddings", "Representation Tradeoffs"),
    "2109.10554": ("Hyperbolic Embeddings", "HoroPCA"),
    "2209.07617": ("Hyperbolic Embeddings", "Trees to Barcodes"),
    "2405.04437": ("Hyperbolic Embeddings", "Hypformer"),
    # Graph Neural Networks
    "1606.07926": ("Graph Neural Networks", "Variational Graph Auto-Encoders"),
    "2005.00625": ("Graph Neural Networks", "Simple and Deep GCNs"),
    "2102.09080": ("Graph Neural Networks", "Neural Bellman-Ford"),
    "2402.03216": ("Graph Neural Networks", "GaLore Memory-Efficient Training"),
    "2408.16672": ("Graph Neural Networks", "MoE-I² Compressing MoE"),
    # Spectral Methods
    "1805.06358": ("Spectral Methods", "Spectral Method and Regularized MLE"),
    "2306.03805": ("Spectral Methods", "k-support Norm Regularization"),
    "2309.06180": ("Spectral Methods", "ℓ₁ Trend Filtering"),
    # System Optimization
    "1906.10732": ("System Optimization", "PipelineLayer"),
    "2010.07611": ("System Optimization", "CheckFreq Checkpointing"),
    "2308.02793": ("System Optimization", "FlashAttention-2"),
    "2309.01127": ("System Optimization", "Long-Context Scaling"),
    "2309.17453": ("System Optimization", "Attention Sinks (Streaming LMs)"),
    "2310.18220": ("System Optimization", "Ring Attention"),
    "2404.02805": ("System Optimization", "GoldFinch RWKV"),
    "2410.10781": ("System Optimization", "Differential Transformer"),
    "2411.05815": ("System Optimization", "Flash Diffusion"),
    "2509.04377": ("System Optimization", "Scaling Cross-Embodied Learning"),
    "2510.09665": ("System Optimization", "Titans: Test-Time Memorization"),
    "2302.06587": ("System Optimization", "Additional optimization paper"),
}


def extract_text_from_pdf(pdf_path: Path) -> str:
    """Extract all text from a PDF file."""
    text_parts = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
    except Exception:  # noqa: BLE001 — pdfplumber raises varied errors (PDFSyntaxError, etc.)
        return ""
    return "\n\n".join(text_parts)


def extract_abstract(text: str) -> str:
    """Extract abstract section from paper text."""
    # Common patterns for abstract
    patterns = [
        r"(?:Abstract|ABSTRACT)[:\s\-—]*\n?(.*?)(?:\n\s*\n|\n(?:1\.?\s*)?(?:Introduction|INTRODUCTION|Keywords|Index Terms))",
        r"(?:Abstract|ABSTRACT)[:\s\-—]*(.*?)(?:Keywords|Index Terms|1\.\s*Introduction)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
        if match:
            abstract = match.group(1).strip()
            # Clean up
            abstract = re.sub(r"\s+", " ", abstract)
            if len(abstract) > 100:  # Sanity check
                return abstract[:2000]  # Limit length

    # Fallback: take first substantial paragraph after title
    paragraphs = text.split("\n\n")
    for raw_p in paragraphs[1:5]:
        stripped_p = raw_p.strip()
        if len(stripped_p) > 200:
            return stripped_p[:2000]
    return "Abstract not found."


def extract_title(text: str) -> str:
    """Extract title from paper text."""
    lines = text.strip().split("\n")
    # Usually title is in first few non-empty lines
    title_lines = []
    for raw_line in lines[:10]:
        stripped_line = raw_line.strip()
        if stripped_line and not stripped_line.startswith("arXiv"):
            # Stop at author line (usually has @ or affiliation markers)
            if "@" in stripped_line or "University" in stripped_line or "Institute" in stripped_line:
                break
            # Stop at abstract
            if stripped_line.lower().startswith("abstract"):
                break
            title_lines.append(stripped_line)
            if len(" ".join(title_lines)) > 150:
                break
    return " ".join(title_lines)[:200] if title_lines else "Title not found"


def extract_sections(text: str) -> list[tuple[str, str]]:
    """Extract main sections from paper."""
    sections = []
    # Look for numbered sections
    pattern = r"\n(\d+\.?\s+[A-Z][^\n]+)\n"
    matches = list(re.finditer(pattern, text))

    for i, match in enumerate(matches[:8]):  # First 8 sections
        section_title = match.group(1).strip()
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else min(start + 3000, len(text))
        content = text[start:end].strip()
        # Limit content
        content = content[:1500] + "..." if len(content) > 1500 else content
        sections.append((section_title, content))

    return sections


def create_markdown(arxiv_id: str, text: str, output_dir: Path) -> Path:
    """Create structured markdown from extracted text."""
    category, short_title = PAPER_CATEGORIES.get(arxiv_id, ("Uncategorized", "Unknown"))

    title = extract_title(text)
    abstract = extract_abstract(text)
    sections = extract_sections(text)

    # Create category directory
    cat_dir = output_dir / category.lower().replace(" ", "-")
    cat_dir.mkdir(parents=True, exist_ok=True)

    md_content = f"""---
arxiv_id: "{arxiv_id}"
category: "{category}"
title: "{title[:100]}"
short_title: "{short_title}"
url: "https://arxiv.org/abs/{arxiv_id}"
pdf_url: "https://arxiv.org/pdf/{arxiv_id}.pdf"
---

# {title}

**arXiv:** [{arxiv_id}](https://arxiv.org/abs/{arxiv_id}) | **Category:** {category}

## Abstract

{abstract}

## Key Sections

"""

    for section_title, content in sections:
        md_content += f"### {section_title}\n\n{content}\n\n"

    md_content += f"""
## Relevance to SSR Framework

This paper contributes to the **{category}** component of the Skunkworks Sentinel RAG framework.

<!-- TODO: Add specific integration notes -->

## Citation

```bibtex
@article{{{arxiv_id.replace(".", "_")},
  title = {{{title}}},
  journal = {{arXiv preprint arXiv:{arxiv_id}}},
  year = {{{arxiv_id[:2]}}}
}}
```
"""

    output_path = cat_dir / f"{arxiv_id}.md"
    output_path.write_text(md_content)
    return output_path


def main() -> None:
    """Extract all arXiv PDFs in the papers directory to structured markdown."""
    papers_dir = Path(__file__).parent
    output_dir = papers_dir / "extracted"
    output_dir.mkdir(exist_ok=True)

    pdf_files = sorted(papers_dir.glob("*.pdf"))

    for pdf_path in pdf_files:
        arxiv_id = pdf_path.stem

        text = extract_text_from_pdf(pdf_path)
        if text:
            create_markdown(arxiv_id, text, output_dir)
        else:
            pass

    # Create index
    create_index(output_dir)


def create_index(output_dir: Path) -> None:
    """Create an index file for all extracted papers."""
    index_content = """# Extracted Papers Index

This directory contains markdown versions of the 50 arXiv papers used in the SSR framework.

## By Category

"""
    categories: dict[str, list[Path]] = {}
    for md_file in output_dir.rglob("*.md"):
        if md_file.name == "index.md":
            continue
        cat = md_file.parent.name
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(md_file)

    for cat in sorted(categories.keys()):
        index_content += f"\n### {cat.replace('-', ' ').title()}\n\n"
        for md_file in sorted(categories[cat]):
            arxiv_id = md_file.stem
            _, short_title = PAPER_CATEGORIES.get(arxiv_id, ("", arxiv_id))
            index_content += f"- [{arxiv_id}]({cat}/{md_file.name}) - {short_title}\n"

    (output_dir / "index.md").write_text(index_content)


if __name__ == "__main__":
    main()
