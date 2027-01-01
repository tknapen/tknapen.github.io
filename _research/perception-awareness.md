---
title: Perception and awareness
order: 4
tagline: "How the brain resolves ambiguity, and how attention and arousal shape what we perceive."
description: "Bistable perception, arousal and the pupil, and eye movements as windows on how the brain settles on what we perceive and keeps perception and action calibrated."
img: /assets/img/themes/perception-awareness.jpg
img_alt: "A rabbit's head with a duck's bill, an object that can be seen as either animal."
redirect_from:
  - /science/bistable_perception/
  - /science/saccadic_adaptation/
---
Any pattern of light on the retina has many possible sources in the world. Bistable displays, such as the Necker cube or different images shown to the two eyes (binocular rivalry), make the ambiguity explicit: perception switches between two interpretations while the input stays the same. We use these switches, together with attention, arousal and eye movements, to study how the brain settles on a percept and keeps perception and action calibrated.

## Approach

What drives perceptual switches has been debated since the 19th century. Hermann von Helmholtz, who described perception as unconscious inference, tied them to attention; Ewald Hering saw a more automatic process. Imaging studies found transient activity in right frontal and parietal cortex around switches, which could reflect their cause ([Brascamp et al., 2017](/publications/2018-1-4-ARP/)). We design stimuli and tasks that separate a switch from its consequences, such as noticing and reporting it. We combine psychophysics with fMRI, intracranial recordings, magnetic resonance spectroscopy, pharmacology and pupillometry. For eye movements, we use gaze-contingent displays that shift a target while the eye is in flight, which drives saccadic adaptation without the observer noticing. How attention changes the way visual cortex samples space is described under [attention fields](/research/computational-models/#attention-fields).

Under constant light, pupil size changes with arousal, and we use its fast responses as a proxy for phasic arousal: the brief activation of the brainstem's neuromodulatory centers. Blinks and eye movements evoke pupil responses of their own, larger than the cognitive ones, so we estimate the response to each kind of event separately, by [deconvolution](/research/computational-models/#separating-overlapping-responses) ([Knapen et al., 2016](/publications/2016-05-18-PO/)).

## What we have found

**Frontoparietal activity follows switches.** Transition-related right frontoparietal activity grew with the duration of a transition, and replayed transitions with realistic durations evoked as much activity as real ones ([Knapen et al., 2011](/publications/2011-07-13-JN/)). When switches were so inconspicuous that observers could not report them, frontoparietal BOLD responses were similarly minimized, indicating that they reflect the switches' consequences rather than their cause ([Brascamp et al., 2015](/publications/2015-10-05-NN/)).

**Inhibition in visual cortex shapes bistable perception.** Models of bistable perception hold that the neural populations representing the two interpretations inhibit each other. Two kinds of evidence support a role for this inhibition. Higher GABA concentrations in visual cortex, measured with magnetic resonance spectroscopy, went with fewer switches and longer percepts in three bistable illusions: binocular rivalry, motion-induced blindness and structure from motion. Lorazepam, which stimulates GABA<sub>A</sub> receptors, slowed the dynamics in the same way, as a model of mutual inhibition predicts ([van Loon et al., 2013](/publications/2013-04-16-CB/)). Laminar 7T imaging of ocular dominance columns (stripes of V1 driven mainly by one eye) separated feedforward input at deep and middle cortical depths from attentional feedback near the surface ([de Hollander et al., 2021](/publications/2021-03-12-NI/)). At 7T, eye-specific rivalry arose from inhibition between adjacent ocular dominance columns in superficial layers of V1, with eye-specific feedback from the intraparietal sulcus biasing these local competitions ([Qian et al., 2025](/publications/2025-11-13-NHB/)). In another drug study, psilocybin changed contextual perception in the Ebbinghaus illusion; see [Computational models](/research/computational-models/) ([Aqil et al., 2025](/publications/2025-11-21-NC/)).

**Illusory changes reverse the visual hierarchy.** In intracranial recordings from two patients, responses to illusory changes during rivalry rose slowly and progressed from higher-order to lower-order visual regions, the reverse of the order for physical changes ([de Jong et al., 2020](/publications/2020-08-17-CB/)).

**What was seen before shapes what is seen next.** Shown continuously, an ambiguous stimulus keeps switching. Shown intermittently, it tends to evoke the same percept on many consecutive presentations. This memory holds more than the last percept: the latest percept has an influence that lasts seconds, and the balance of dominance over at least the preceding minute has a longer one ([Brascamp et al., 2008](/publications/2008-01-30-PO/)). A neutral stimulus shown in the interval reduces the bias ([Kanai et al., 2007](/publications/2007-08-13-VR/)). The memory spreads across the visual field in a retinal frame of reference, consistent with a locus in retinotopic sensory cortex ([Knapen et al., 2009](/publications/2009-12-16-JoV/)). After pre-exposure, the familiar percept dominates when the stimulus appears, but the alternative dominates during prolonged viewing ([de Jong et al., 2012](/publications/2012-01-25-PO/)).

**The pupil separates perception from action.** At perceptual changes, the pupil showed a dilation tied to task execution and a constriction tied to the perceptual transient. The pattern suggests that arousal-linked neuromodulation shapes action but not perception in this setting ([Brascamp et al., 2021](/publications/2021-08-11-EL/)). During perceptual decisions, the pupil dilated more before yes than before no choices, most of all in conservative observers choosing yes against their bias ([de Gee et al., 2014](/publications/2014-01-22-PNAS/)). In sensory-motor decisions, large pupil responses predicted reduced decision bias. In fMRI, this reduction was predicted by pupil-linked responses of brainstem centers that control cortical arousal, including the noradrenergic locus coeruleus ([de Gee et al., 2017](/publications/2017-04-10-EL/)).

**Saccadic adaptation can be global.** Adapting saccades in all directions at once produced spatially generalized adaptation ([Rolfs et al., 2010](/publications/2010-06-25-VR/)). Fast learning contributed to the adaptation of reactive saccades (elicited by a salient stimulus in the periphery) but was nearly absent for voluntary ones (scanning saccades that depend on a goal) ([van Es and Knapen, 2019](/publications/2019-01-16-PO/)).

**Theories of consciousness.** With colleagues, we have argued that integrated information theory is unscientific because its core claims cannot be tested even in principle ([Klincewicz et al., 2025](/publications/2025-03-10-NN/)).

## Open questions

Which parts of the brain's response to a switch cause it, and which follow from noticing and reporting it? How do local competition in sensory cortex and parietal feedback divide the work of resolving ambiguity?
