# CleanSweep

[![Tests](https://img.shields.io/github/actions/workflow/status/broadinstitute/cleansweep/tests.yml?branch=main&label=tests)](https://github.com/broadinstitute/cleansweep/actions/workflows/tests.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/broadinstitute/cleansweep/badges/coverage.json)](https://github.com/broadinstitute/cleansweep/actions/workflows/tests.yml)
[![Docs](https://img.shields.io/github/actions/workflow/status/broadinstitute/cleansweep/docs.yml?branch=main&label=docs)](https://broadinstitute.github.io/cleansweep)

CleanSweep finds single nucleotide variants (SNVs) of a specific bacterial strain
using sequencing data from a plate sweep. Plate sweeps, also known as plate 
metagenomes, are culture-based, mixed-strain communities potentially containing
several strains.

When reads from several strains are aligned to a reference genome, a variant
caller cannot distinguish between true variation and spurious variants resulting 
from the alignment of regions originating from homologous regions in other 
strains in the sample. Some metagenomic tools solve this issue by ignoring 
variants in regions of homology to other strains in the sample; however, this 
limits the analysis to a small, sample-dependent portion of the 
genome, increasing the uncertainty of some downstream applications or masking
variants of interest. 

CleanSweep picks out the variants that belong to the strain you are interested in 
(the *target strain*) and removes those that come from the other strains in the 
sample (the *background strains*). It relies on a simple idea: all the alleles of 
the target strain should be covered by a similar number of reads. This allows it
to call variants along the entire genome more accurately than other tools.

CleanSweep also includes functionality to inspect the variant calling results and 
to combine variant calling results from various samples into input to downstream
tools for phylogenetic analyses and genomic epidemiology investigation.

### Use cases

- Call the variants of a strain in a plate sweep without isolating colonies.
- Build a multiple sequence alignment of a strain across samples for
  phylogenetic or transmission analyses.

Read more in the [User Guide](https://broadinstitute.github.io/cleansweep).

## Installation

With [Bioconda](https://bioconda.github.io) (includes all the required programs, plus Pilon):

```bash
conda create -n cleansweep -c conda-forge -c bioconda cleansweep pilon
conda activate cleansweep
```

From source, with the required programs (bcftools, MUMmer, BWA, samtools) installed by conda:

```bash
git clone https://github.com/broadinstitute/cleansweep.git
cd cleansweep
conda create -n cleansweep -c conda-forge -c bioconda python=3.12 bcftools mummer4 bwa samtools pilon
conda activate cleansweep
pip install .
```

With Docker (Pilon not included):

```bash
docker pull us-central1-docker.pkg.dev/gcid-bacterial/gcid-bacterial/cleansweep:v1.0.0
```

See the [installation guide](https://broadinstitute.github.io/cleansweep/installation.html) for details.

## Quick start

You need the reads of the plate sweep, the genome of the target strain, and the genomes of the other strains in the sample (for example, from [StrainGE](https://strainge.readthedocs.io)).

```bash
# 1. Build a reference with the target and background genomes
cleansweep prepare target.fa --background other1.fa other2.fa --output prepare

# 2. Align the reads
cleansweep align reads_1.fq.gz reads_2.fq.gz --reference prepare/cleansweep.reference.fa --output alignment.bam

# 3. Call variants with Pilon, then compress and index the VCF
pilon --genome prepare/cleansweep.reference.fa --frags alignment.bam --output sample --outdir pilon \
    --changes --vcf --fix bases --nostrays --duplicates
bcftools view pilon/sample.vcf -O z -o pilon/sample.vcf.gz
bcftools index pilon/sample.vcf.gz

# 4. Keep the variants of the target strain
cleansweep filter pilon/sample.vcf.gz prepare/cleansweep.prepare.swp filter

# 5. Summarize the results
cleansweep inspect filter/cleansweep.variants.vcf inspect --cleansweep filter/cleansweep.filter.swp --how all
```

Variants of the target strain have `PASS` in the `FILTER` column of `filter/cleansweep.variants.vcf`. To combine many samples into an alignment, see `cleansweep collection` in the [user guide](https://broadinstitute.github.io/cleansweep/user_guide.html).
