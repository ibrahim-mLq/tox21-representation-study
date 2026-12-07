# Tox21 Representation Study

Testing whether toxicity prediction models are as good as their published
numbers suggest.

This predicts activity against laboratory assay targets. That itself is worth 
doing more investigation on, though it is not actual evidence that the compound can cause harm.

This project is a work in progress and will be completed by early-mid january.

## Why?

Chemical datasets are full of near-duplicate molecules. Split them randomly and
a model gets tested on structures it has basically already seen, so the score
looks better than the model is. Split by scaffold and the test molecules are
genuinely unfamiliar.

That matters because the whole point of these models is ranking new chemistry —
deciding which compounds are worth the cost of a lab assay. A model that only
ranks well among familiar structures is reliable exactly where it isn't needed.

## What I am trying to build

- A measurement of how much performance drops from random to scaffold splitting,
  across all 12 Tox21 targets, with confidence intervals rather than single
  numbers.
- A comparison of whether that drop is smaller for a graph neural network that
  learns its own representation than for fixed fingerprints.
- An applicability domain check: for any new molecule, how similar it is to the
  training set, and a warning when it isn't. A model that says "I don't know
  this chemistry" is more useful than one that confidently guesses.
- Notes on what would be required before something like this could inform a
  clinical or regulatory decision.

Nothing here is novel — scaffold splits are known to be harder. The aim is a
careful measurement, honestly reported, with a usable output.

## Data used

Tox21 via MoleculeNett
