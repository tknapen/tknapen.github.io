---
title: Computational models
order: 3
tagline: "Encoding models that connect sensory input, brain responses and behavior."
description: "Population receptive field, connective field and normalization models that explain brain responses with biologically interpretable parameters, and models of learning and the pupil."
img: /assets/img/themes/computational-models.jpg
img_alt: "Connective field model on the cortical surface: changing the field's center and size changes which part of the source map predicts a response."
redirect_from:
  - /science/connective_fields/
  - /science/prf_project/
---
Our encoding models explain a brain response from the sensory input or from activity elsewhere in the brain, using parameters with a biological meaning. We then ask how those parameters vary across brain regions, how they change with attention and neurochemistry, and how they relate to behavior.

## Approach

An fMRI voxel samples hundreds of thousands of neurons. On a retinotopic map, neurons with similar receptive fields lie close together, so each voxel has a preference: its population receptive field (pRF), the region of visual space it responds to (reviewed in [Dumoulin and Knapen, 2018](/publications/2018-6-11-ARVS/)). We fit pRF models to responses to mapping stimuli and extend them with computations such as divisive normalization.

### A pRF model in three steps

**From stimulus to signal.** A mapping stimulus, here a bar that sweeps across the visual field, drives a voxel whenever it overlaps the voxel's receptive field. The model turns that overlap into a predicted neural response and then, through the hemodynamic response, into a predicted blood-oxygen-level-dependent (BOLD) time series.

{% include clip.html id="stimulus-to-bold" %}

**A chain of stages.** The prediction comes from a sequence of operations on the stimulus: extracting features (reviewed in [Roth et al., 2024](/publications/2024-06-21-chapter/)), pooling them over space with the receptive field, transforming the pooled signal, neural dynamics and the hemodynamic response. Most stages have parameters of their own, and the pRF models we use differ in what these stages compute.

{% include clip.html id="model-as-chain" %}

**Fitting.** For each voxel we search for the parameters whose prediction best matches the measured time series: first a grid search over candidate positions and sizes, then iterative refinement of the best candidate.

{% include clip.html id="grid-and-fit" %}

### Dividing by a normalization pool

In the divisive normalization pRF model, the transformation stage is a division. A Gaussian activation pool drives the response, and a larger Gaussian normalization pool at the same position divides it ([Aqil et al., 2021](/publications/2021-11-15-PNAS/)). The two animations below are simulations of this model, computed with [prfmodel](/software/) for illustrative parameter values.

**A bar crosses the pRF.** The activation pool responds only while the bar is near the pRF; the normalization pool responds over a wider range. Their ratio peaks at the pRF and falls slightly below baseline on either side, where the bar drives the normalization pool but hardly the activation pool: surround suppression.

{% include clip.html id="dn-bar-sweep" %}

**A disc grows over the pRF.** The response rises while the disc fills the activation pool, and then falls as the disc keeps filling the normalization pool: larger stimuli give smaller responses, known as oversaturation. In the simulation, a larger normalization constant gives a weaker response that falls less, and the fall disappears when the two pools have the same size.

{% include clip.html id="dn-size-tuning" %}

### Attention fields

Attending a location pulls pRFs toward it. Attention field models describe this as a multiplication: the pRF is multiplied by a Gaussian attention field centered on the attended location, and the product lies closer to that location. The narrower the attention field, the larger the shift.

{% include clip.html id="attention-field" %}

The animation shows the simplest form of the model, with parameter values chosen to make the shift easy to see. The model that fits our data best is slightly more complex: it adds an offset to the attention field. It is described in [Sheikh Abdirashid et al. (2025)](/publications/2025-09-02-JoV/).

### From brain to brain

Connective field models apply the same idea from brain to brain. They explain a region's responses from a Gaussian patch of activity on a topographic source map such as primary visual cortex (V1). Depending on the source map, the patch's center stands for a location in visual space or a position on the body, and its size, in millimeters of cortex, measures the spatial scale of integration. They need only brain activity, so they can be fit to data from any experiment, including movie watching and rest ([Knapen, 2021](/publications/2021-01-12-PNAS/)).

{% include clip.html id="connective-field" %}

### Separating overlapping responses

Events in an experiment often follow each other faster than the responses they evoke, so the responses overlap in the measured signal. Deconvolution treats the signal as a sum of one response per kind of event, shifted to the time of each event, and solves for the shapes of those responses by linear regression, without assuming a shape in advance. We use it for pupil size and for fMRI ([Knapen et al., 2016](/publications/2016-05-18-PO/)); it is implemented in [nideconv](/software/).

{% include clip.html id="deconvolution" %}

### Models of learning

For behavior and the pupil, we use reinforcement learning models. Such a model keeps a value belief for each option. After every outcome it updates the belief by a fraction, the learning rate, of the prediction error: the difference between the outcome and the belief. Fitted to a participant's choices, the model gives trial-by-trial estimates of beliefs and prediction errors, which we compare with pupil size and BOLD responses.

Our model-fitting software is listed under [software and data](/software/).

## What we have found

**Normalization explains diverse pRF responses.** A pRF model based on divisive normalization captured seemingly disparate response signatures in human visual cortex with a single computation, and outperformed existing pRF models; its parameters varied systematically across the visual hierarchy ([Aqil et al., 2021](/publications/2021-11-15-PNAS/)).

**Normalization and neurochemistry.** Across regions of visual cortex, the model's parameters covaried with receptor densities from an independent positron emission tomography atlas. The activation constant, a constant added to the drive of the activation pool, was higher where GABA receptor density was higher and lower where serotonin 5-HT<sub>1A</sub> density was higher ([Aqil et al., 2024](/publications/2024-01-03-SA/)). This evidence is correlational, and the two measures come from different people. A drug study tested the link. In a randomized, double-blind, placebo-controlled crossover study, 5 mg and 10 mg of psilocybin, a serotonergic psychedelic, increased the Ebbinghaus illusion by about 40% and 60% relative to placebo. In 7T fMRI, psilocybin reduced surround suppression in V1, V2 and V3, which the normalization model captured as a lower activation constant. The relation between the cortical and the perceptual change across individuals is limited by sample size (12 participants with fMRI) ([Aqil et al., 2025](/publications/2025-11-21-NC/)).

**Attention changes how visual cortex samples space.** Attention pulls pRFs toward the attended location, as an [attention field](#attention-fields) predicts. Spatial and feature-based attention interacted in this resampling, in a way explained by variations in the precision of the attention field ([van Es et al., 2018](/publications/2018-12-07-EL/)). Attention focused on a 0.1° target at fixation attracted pRFs more strongly than attention distributed over the display ([Sheikh Abdirashid et al., 2025](/publications/2025-09-02-JoV/)). Lowering stimulus contrast from 80% to 5% changed response amplitudes but not the attraction, as attention field models predict and a Bayesian account does not ([Sheikh Abdirashid et al., 2025, preprint](/publications/2025-07-04-bioRxiv/)).

**Learning signals in the pupil, visual cortex and striatum.** In a reinforcement learning task, the human pupil dilated before a choice with trial-by-trial value beliefs. After feedback, early dilation scaled with value uncertainty and later constriction with signed reward prediction errors ([Van Slooten et al., 2018](/publications/2018-11-30-PCB/)). In visual cortex, BOLD responses related to value beliefs during choice and to signed prediction errors after outcomes, and helped predict later value-based choices ([Jahfari et al., 2020](/publications/2020-04-01-CC/)). In Parkinson's disease, dopaminergic medication lowered learning rates for negative outcomes and the striatum's sensitivity to prediction errors ([McCoy et al., 2019](/publications/2019-11-20-B/)).

## Open questions

Can a small set of canonical computations, with parameters set by local neurochemistry, account for responses beyond visual cortex? How should encoding models handle the eye movements and complex input of natural vision, as in [Arrow of Time](/arrow-of-time/)? To make these models easier to apply and extend, the Popylar project develops [prfmodel](/software/), a community Python package for pRF and connective field modeling. Version 0.2.0 was released for our [workshop in Coimbra](/2026/11/06/popylar-workshop-coimbra.html) in November 2026.
