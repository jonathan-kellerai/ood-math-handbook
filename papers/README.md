# arXiv Papers for OOD Math Handbook

This directory contains the 50 arXiv papers referenced in the OOD Math Handbook mathematical framework.

## Download All Papers

Run this bash script to download all papers:

```bash
#!/bin/bash
cd "$(dirname "$0")"

# Paper IDs
papers=(
"0805.2479" "0812.0197" "1212.1247" "1512.01700" "1606.07926"
"1608.06039" "1611.08631" "1703.05487" "1711.01851" "1805.02867"
"1805.06358" "1806.10254" "1807.05172" "1903.05662" "1906.10732"
"1909.13144" "2001.05915" "2005.00625" "2005.12692" "2007.08369"
"2008.05000" "2009.08972" "2010.07611" "2102.07115" "2102.09080"
"2109.10554" "2112.02880" "2207.01405" "2209.07617" "2210.17312"
"2301.07191" "2302.01204" "2302.06587" "2303.07675" "2306.03805"
"2308.02793" "2309.01127" "2309.06180" "2309.17453" "2310.18220"
"2402.03216" "2404.02805" "2405.04437" "2408.16672" "2410.03889"
"2410.10781" "2411.05815" "2412.07805" "2509.04377" "2510.09665"
)

for paper in "${papers[@]}"; do
    echo "Downloading $paper..."
    curl -L -o "${paper}.pdf" "https://arxiv.org/pdf/${paper}.pdf"
    sleep 1
done

echo "Downloaded $(ls -1 *.pdf 2>/dev/null | wc -l) papers"
```

## Papers by Category

### Matrix Completion (3 papers)

- 1212.1247 - Universal Singular Value Thresholding
- 2001.05915 - Adaptive SVT
- 1703.05487 - Accelerated Soft-Impute

### Optimal Transport (3 papers)

- 1711.01851 - Overrelaxed Sinkhorn-Knopp
- 2303.07675 - Sinkhorn-Flow
- 2102.07115 - Sliced Multi-Marginal OT

### Persistent Homology (5 papers)

- 2410.03889 - Geospatial Anomaly Detection via TDA
- 1512.01700 - Stabilizing Persistent Homology
- 2301.07191 - Vietoris-Rips Construction
- 2412.07805 - Distilled VR Filtration
- 2005.12692 - Cubical Ripser

### Zigzag Persistence (4 papers)

- 0812.0197 - Zigzag Persistence (Foundational)
- 2009.08972 - Hopf Bifurcations Detection
- 1608.06039 - Zigzag Cohomology
- 1807.05172 - Discrete Morse Theory for Zigzag

### Change Point Detection (4 papers)

- 2210.17312 - Neural Network CUSUM
- 2302.01204 - Laplacian Change Point
- 2007.08369 - Nonparametric Sequential Detection
- 1611.08631 - Panel Data Double CUSUM

### Quantization (6 papers)

- 2008.05000 - Degree-Quant for GNNs
- 2207.01405 - I-ViT Integer-only
- 1903.05662 - Straight-Through Estimator
- 2112.02880 - AdaSTE
- 1909.13144 - Additive Powers-of-Two
- 1805.02867 - Online Normalizer for Softmax

### Hyperbolic Embeddings (5 papers)

- 0805.2479 - Greedy Forwarding in Scale-Free Networks
- 1806.10254 - Representation Tradeoffs
- 2109.10554 - HoroPCA
- 2209.07617 - Trees to Barcodes
- 2405.04437 - Hypformer

### Graph Neural Networks (5 papers)

- 1606.07926 - Variational Graph Auto-Encoders
- 2005.00625 - Simple and Deep GCNs
- 2102.09080 - Neural Bellman-Ford
- 2402.03216 - GaLore Memory-Efficient Training
- 2408.16672 - MoE-I² Compressing MoE

### Spectral Methods (3 papers)

- 1805.06358 - Spectral Method and Regularized MLE
- 2306.03805 - k-support Norm Regularization
- 2309.06180 - ℓ₁ Trend Filtering

### System Optimization (12 papers)

- 1906.10732 - PipelineLayer
- 2010.07611 - CheckFreq Checkpointing
- 2308.02793 - FlashAttention-2
- 2309.01127 - Long-Context Scaling
- 2309.17453 - Attention Sinks (Streaming LMs)
- 2310.18220 - Ring Attention
- 2404.02805 - GoldFinch RWKV
- 2410.10781 - Differential Transformer
- 2411.05815 - Flash Diffusion
- 2509.04377 - Scaling Cross-Embodied Learning
- 2510.09665 - Titans: Test-Time Memorization
- 2302.06587 - Additional optimization paper

---

**Total: 50 papers**  
Last Updated: 2026-01-22
