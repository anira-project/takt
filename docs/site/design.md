# Design

## Pipeline

```text
ONNX model  ->  importer  ->  planner (load time)  ->  plan  ->  process(sample)
                                   |                     |
                             kernel registry       arena, packed weights, state
```

The **importer** turns an ONNX graph into takt's own model description. The conversion is deterministic.

The **planner** runs once, at load time. It checks shapes, folds normalisations into the neighbouring layers, packs
weights for the chosen kernels, lays out one memory arena and writes a flat list of steps.

The **plan** is what runs on the audio thread: straight-line code over memory that already exists.

## Principles

1. **Everything at load time.** Shapes, memory, kernel choice and state are fixed before the first sample.
2. **Streaming is explicit.** Each layer states what it keeps between steps (past frames, recurrent state) and
   computes only what new input changes.
3. **State stays exact.** What is carried across steps stays in full precision.
4. **One reference.** Every kernel has a plain scalar version. Every optimised version is tested against it.
5. **One thread.** No thread pool inside. The caller decides where takt runs.
6. **Documented CPU features only.** Detected at run time through the operating system.

## Layers and kernels

A **layer** owns its state and knows how to prepare, step and reset. Convolutions along time keep a ring of past
frames and compute one new frame per step. Recurrent layers (GRU, LSTM) and state-space layers step once per frame.

A **kernel** is a stateless leaf function: small matrix products, recurrent cells, scans, activations. Each exists as
a scalar reference plus versions per instruction set. The planner picks one per layer, once.

Kernels can be specialised for a fixed width. That pays off for narrow models and matters little for wide ones, so
specialisation is added where measurements show it helps.

## Precision

Precision is a choice made at load time, never a silent default.

- `exact`: full precision, exact activations.
- `fast`: named switches, each off by default, such as 16-bit weights or approximated activations.

The planner enforces two rules whatever the switches say: carried state stays in full precision, and no
approximation is applied to a gate that integrates across steps. A model ships with the set of switches that was
measured for it.

## Repository layout

```text
include/takt/   public headers: model, policy, kernels, layers
src/            importer, planner, kernels per instruction set
tools/          bench, parity, profile, render
tests/          reference against optimised, per kernel, per layer, end to end
models/         small public test models and reference outputs
```
