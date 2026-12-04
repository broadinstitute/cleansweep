CleanSweep
==========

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

Use cases
---------

- Call the variants of a strain in a plate sweep without isolating colonies.
- Build a multiple sequence alignment of a strain across samples for
  phylogenetic or transmission analyses.

How it works
------------

A CleanSweep run has five steps. Each step is a command, except variant
calling, which currently relies on `Pilon <https://github.com/broadinstitute/pilon>`_,
which must be installed and run separately.

1. ``cleansweep prepare`` builds a reference with the genomes of the target
   and background strains. Regions of the background genomes that are also
   in the target genome are removed.
2. ``cleansweep align`` aligns the reads to that reference.
3. Pilon calls variants.
4. ``cleansweep filter`` decides which variants belong to the target strain and 
    outputs a VCF file with the variants in the target strain.
5. ``cleansweep inspect`` summarizes the results and draws plots.

With results from several samples, ``cleansweep collection`` combines VCFs from 
multiple samples analyzed with ``cleansweep filter`` into a multiple sequence 
alignment FASTA.

Quick start
-----------

You need the reads of the plate sweep and the genomes (FASTA) of the strains
it contains. A strain detection tool such as
`StrainGE <https://strainge.readthedocs.io>`_ can tell you which strains are
present. We recommend using StrainGE, and CleanSweep has functionality to
read StrainGE outputs when preparing a reference for alignment; however, you 
could use any other strain detection tool, as long as it provides you with a 
set of FASTA files representing strains detected in the sample.

.. code-block:: bash

   # 1. Build the reference
   cleansweep prepare target.fa --background other1.fa other2.fa --output prepare

   # 2. Align the reads
   cleansweep align reads_1.fq.gz reads_2.fq.gz \
       --reference prepare/cleansweep.reference.fa \
       --output alignment.bam --threads 4

   # 3. Call variants with Pilon, then compress and index the VCF
   pilon --genome prepare/cleansweep.reference.fa --frags alignment.bam \
       --output sample --outdir pilon \
       --changes --vcf --fix bases --nostrays --duplicates
   bcftools view pilon/sample.vcf -O z -o pilon/sample.vcf.gz
   bcftools index pilon/sample.vcf.gz

   # 4. Keep the variants of the target strain
   cleansweep filter pilon/sample.vcf.gz prepare/cleansweep.prepare.swp filter --threads 4

   # 5. Summarize the results
   cleansweep inspect filter/cleansweep.variants.vcf inspect \
       --cleansweep filter/cleansweep.filter.swp --how all

Variants of the target strain have ``PASS`` in the ``FILTER`` column of
``filter/cleansweep.variants.vcf``. The :doc:`user_guide` explains each step.

.. important::

   CleanSweep was specifically designed to work with plate sweep data and has not been 
   validated with pure, uncultured metagenomes. We advise caution if applying CleanSweep
   to uncultured metagenomes, and do not recommend using it to call variants for strains
   with <20x depth of coverage.

.. toctree::
   :maxdepth: 2
   :caption: Contents

   installation
   user_guide
   api
