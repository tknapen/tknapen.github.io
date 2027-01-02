---
title: Precision neuroimaging
order: 2
tagline: "Intensive, high-quality measurements in individual brains, collected to be shared as open datasets."
description: "Many hours of high-quality 7T fMRI in individual brains, fast targeted acquisition, quantitative MRI and combined fMRI and MEG, and the datasets this work produces."
img: /assets/img/themes/precision-imaging.jpg
img_alt: "Inflated cortical surfaces from the Arrow of Time dataset, colored by preferred polar angle (left) and eccentricity (right), estimated from the pRF mapping experiment (top) and from a motion-energy model of responses to the videos (bottom)."
---
Testing a model voxel by voxel takes many hours of high-quality data from one brain. Other questions need a fast measurement at one location, or timing that fMRI alone cannot give. We design experiments, acquisition methods and analyses for these measurements, and prepare the resulting data for open release.

## Approach

Large open fMRI datasets come in two kinds. Wide datasets, such as the Human Connectome Project (HCP), scan a hundred or more people for a few hours each, which suits questions about variation across a population. Deep datasets scan a few people for many hours each, which suits questions about how one brain works. With colleagues, we have described the principles of a form of deep sampling that we call intensive fMRI: design experiments that allow a rich space of hypotheses, scan more, optimize data quality, and share the data so that others can use them ([Kupers et al., 2024](/publications/2024-10-24-TINS/)). The aim is a general-purpose dataset that supports computational modeling of single voxels. The Natural Scenes Dataset, in which 8 participants each viewed 9,000 to 10,000 natural scenes over 30 to 40 sessions, is an example; our [nsd_access](/software/) package loads its data. We collect an intensive dataset of our own and reanalyze wide ones.

{% capture datasets_caption %}Three 7T fMRI datasets by number of participants and hours of fMRI per participant; both axes are logarithmic. The 7T data of the Human Connectome Project (HCP) are wide: about 2.5 hours in each of 181 participants with complete retinotopy data, made up of an hour of rest, an hour of video watching and 30 minutes of retinotopy ([Benson et al., 2018](https://doi.org/10.1167/18.13.23); [Hedger et al., 2025](/publications/2025-11-26-NAT/)). The Natural Scenes Dataset, with 30 to 40 sessions of twelve 5-minute runs per participant ([Prince et al., 2022](https://doi.org/10.7554/eLife.77599)), and Arrow of Time are deep.{% endcapture %}
{% include fig-datasets.html caption=datasets_caption %}

Our intensive dataset, [Arrow of Time](/arrow-of-time/), is built on one manipulation: each of over 2,000 brief naturalistic videos is shown four times, twice as recorded and twice played backward. Reversal leaves every frame intact and keeps the amount of motion, but it turns many clips into events that do not happen: water climbs back into a glass, a fallen object rises. The comparison therefore asks which responses depend on how the world unfolds in time, and not only on what is in the image. The dataset has 15 hours of 7 tesla (7T, ultra-high-field) fMRI per participant (1.7 mm isotropic, repetition time 1.6 s) in eight participants, plus retinotopy and motion-energy localizers that tie each person's responses to their own visual field maps.

Line-scanning fMRI gives up volume coverage. It records a single line through cortex, one sample every 250 µm along the line and every 200 ms. For comparison, the volumes of Arrow of Time have 1.7 mm voxels and take 1.6 s each. Magnetoencephalography (MEG) adds millisecond timing to fMRI's spatial detail.

## What we have found

**Line-scanning in humans.** Our 7T implementation sampled blood-oxygen-level-dependent (BOLD) responses every 250 µm along the line, with a repetition time of 200 ms. Its t-statistics corresponded with those of conventional gradient-echo imaging matched in temporal resolution and voxel volume (R = 0.6 ± 0.2) ([Raimondo et al., 2021](/publications/2021-08-20-JCBFM/)). Multi-echo readouts and denoising raised the temporal signal-to-noise ratio, the mean signal divided by its fluctuation over time, from 4.0 to 36.2, and image-based navigators added motion correction ([Raimondo et al., 2022](/publications/2022-11-17-JNM/)). A spin-echo version gave a sharper line profile, at a cost in functional sensitivity ([Raimondo et al., 2023](/publications/2023-01-10-MAGMA/)).

**Targeting a chosen location.** We select a target on each participant's cortical surface from its anatomy and its [population receptive field](/research/computational-models/) (pRF), place the line there in a second session, and tailor the stimuli to it. For most participants, pRF estimates from the line resembled the target's; target and best-matching V1 location were on average about 5.5 mm apart ([Heij et al., 2023](/publications/2023-08-22-HBM/)).

**Timing from fMRI and MEG.** A forward model that predicts MEG responses from each individual's fMRI visual field maps revealed a processing hierarchy across them: V1 captured most of the variance in the MEG sensors, and did so earlier than extrastriate areas ([Eickhoff et al., 2026](/publications/2026-07-10-PCB/)).

**Cortical microstructure in depression.** Quantitative 7T MRI measured T1 (a proxy for intracortical myelin) and T2\* (a proxy for iron) in 48 patients with major depressive disorder and 10 controls. Diagnosis and symptom severity were both associated with higher T1 in lateral orbitofrontal cortex, read as lower intracortical myelin; T2\* showed no such relation ([Heij et al., 2024](/publications/2024-06-20-TP/)).

**Body maps from large open datasets.** In 7T data from 174 Human Connectome Project participants, a model that maps body-part and visual field tuning at once produced detailed body-part tuning maps from about an hour of rest per participant; during video watching, it revealed an array of somatotopic body maps across the dorsolateral visual system ([Hedger et al., 2025](/publications/2025-11-26-NAT/)). See also [Topographic maps](/research/topographic-maps/).

## Open questions

How well do models fit to many hours of data in one brain generalize to new stimuli and to other people? Which questions need a dense, multipurpose dataset, and which a fast measurement aimed at one location? We are preparing [Arrow of Time](/arrow-of-time/) as an open resource. {{ site.data.lab.aot.release }} You can [sign up to be notified]({{ site.data.lab.aot.signup }}).
