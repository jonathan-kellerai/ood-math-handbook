#!/usr/bin/env python3
# ruff: noqa: T201
"""Batch process papers into interactive HTML with Night Ops theme."""

import subprocess
import time
from pathlib import Path


# Paper categories and their preferred diagram types
DIAGRAM_TYPES = {
    "matrix-completion": "architecture",
    "optimal-transport": "workflow",
    "persistent-homology": "dependency",
    "zigzag-persistence": "dependency",
    "change-point-detection": "workflow",
    "quantization": "architecture",
    "hyperbolic-embeddings": "architecture",
    "graph-neural-networks": "architecture",
    "spectral-methods": "dependency",
    "system-optimization": "architecture",
}


def get_all_papers(extracted_dir: Path) -> list[tuple[Path, str]]:
    """Get all paper markdown files with their categories."""
    papers: list[tuple[Path, str]] = []
    for category_dir in extracted_dir.iterdir():
        if category_dir.is_dir():
            category = category_dir.name
            papers.extend(
                (paper_file, category) for paper_file in category_dir.glob("*.md") if paper_file.name != "index.md"
            )
    return sorted(papers, key=lambda x: x[0].stem)


def process_paper(paper_file: Path, category: str, output_dir: Path) -> tuple[str, bool, str]:
    """Process a single paper using knowledge-annotator-agent via claude CLI."""
    arxiv_id = paper_file.stem
    diagram_type = DIAGRAM_TYPES.get(category, "architecture")

    # Create output directory
    cat_output = output_dir / category
    cat_output.mkdir(parents=True, exist_ok=True)
    output_file = cat_output / f"{arxiv_id}.html"

    # Build the prompt for the agent
    prompt = f"""Transform the markdown file at {paper_file} into an interactive HTML page.

IMPORTANT: Use the Night Ops crimson theme with these colors:
- Primary accent: #ff6b6b (crimson red)
- Background: #0a1219 (dark navy)
- Grid lines: rgba(255, 107, 107, 0.06)
- Font: JetBrains Mono

Include:
1. Knowledge Callout Boxes (Key Insight, Best Practice, Lesson Learned, Anti-Pattern, Citation)
2. A Mermaid {diagram_type} diagram showing concept relationships
3. Clickable annotations for key terms
4. Dark theme with crimson accents matching the SSR Night Ops design

Link to the CSS at: ../assets/night-ops-theme.css

Output the HTML to: {output_file}"""

    try:
        # Use claude CLI to invoke the knowledge-annotator-agent.
        # check=False: success is determined by output file existence, not exit code.
        subprocess.run(  # noqa: S603
            ["claude", "-p", prompt],  # noqa: S607
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
            cwd=paper_file.parent.parent.parent,
        )

        if output_file.exists():
            return (
                arxiv_id,
                True,
                f"Created {output_file.relative_to(output_dir.parent)}",
            )
        return (arxiv_id, False, "Failed: output not created")

    except subprocess.TimeoutExpired:
        return (arxiv_id, False, "Timeout after 120s")
    except OSError as e:
        return (arxiv_id, False, str(e))


def process_batch(
    papers: list[tuple[Path, str]],
    output_dir: Path,
    batch_num: int,
    total_batches: int,
) -> list[tuple[str, bool, str]]:
    """Process a batch of papers and return per-paper results."""
    print(f"\n{'=' * 60}")
    print(f"BATCH {batch_num}/{total_batches} - Processing {len(papers)} papers")
    print(f"{'=' * 60}\n")

    results: list[tuple[str, bool, str]] = []
    for i, (paper_file, category) in enumerate(papers, 1):
        print(
            f"  [{i}/{len(papers)}] {category}/{paper_file.stem}...",
            end=" ",
            flush=True,
        )
        arxiv_id, success, message = process_paper(paper_file, category, output_dir)
        status = "OK" if success else "FAIL"
        print(f"{status}")
        if not success:
            print(f"       Error: {message}")
        results.append((arxiv_id, success, message))

    return results


def main() -> None:
    """Entry point: discover papers, process them in batches, and print a summary."""
    papers_dir = Path(__file__).parent
    extracted_dir = papers_dir / "extracted"
    output_dir = papers_dir.parent / "docs" / "papers"

    # Get all papers
    all_papers = get_all_papers(extracted_dir)

    # Skip first paper (already processed)
    first_paper = "1512.01700"
    papers_to_process = [(p, c) for p, c in all_papers if p.stem != first_paper]

    print(f"Found {len(all_papers)} total papers")
    print(f"Already processed: {first_paper}")
    print(f"Remaining to process: {len(papers_to_process)}")

    # Process in batches of 5
    batch_size = 5
    batches = [papers_to_process[i : i + batch_size] for i in range(0, len(papers_to_process), batch_size)]

    print(f"\nProcessing in {len(batches)} batches of {batch_size}")
    print(f"Output directory: {output_dir}")

    all_results: list[tuple[str, bool, str]] = []
    for batch_num, batch in enumerate(batches, 1):
        results = process_batch(batch, output_dir, batch_num, len(batches))
        all_results.extend(results)

        # Brief pause between batches
        if batch_num < len(batches):
            print("\nPausing before next batch...")
            time.sleep(2)

    # Summary
    print(f"\n{'=' * 60}")
    print("PROCESSING COMPLETE")
    print(f"{'=' * 60}")

    successes = sum(1 for _, success, _ in all_results if success)
    failures = sum(1 for _, success, _ in all_results if not success)

    print(f"Successful: {successes}/{len(all_results)}")
    print(f"Failed: {failures}/{len(all_results)}")

    if failures > 0:
        print("\nFailed papers:")
        for arxiv_id, success, message in all_results:
            if not success:
                print(f"  - {arxiv_id}: {message}")


if __name__ == "__main__":
    main()
