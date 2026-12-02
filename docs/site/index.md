# takt

A real-time safe inference engine for audio and speech models. It runs on the audio thread, sample by sample,
natively and in the browser.

**Status:** concept. There is no code yet.

## The problem

Inference engines allocate, lock and start threads while they compute. Audio software therefore moves inference to
extra threads. That is what [anira](https://anira-project.github.io/anira/) does, and it costs latency.

Some places have no extra thread to give:

- **The browser.** Threads in WebAssembly need cross-origin isolation, which many web apps cannot enable. Web
  Workers get no real-time priority.
- **Embedded and small devices.** Few cores, tight memory.
- **Hosts that want one thread** and a run time they can predict.

There, people write a small engine by hand for each model. takt does that work once, for every model it supports.

## What takt is

- **Real-time safe.** Memory and computation order are planned when the model is loaded. After that: no allocation,
  no lock, no system call, no extra thread.
- **Sample by sample.** With every incoming sample, takt computes everything the model already allows. Inside, it
  bundles work for SIMD; the load stays even instead of peaking at the end of a block.
- **Fast.** Kernels per architecture (NEON, SSE, AVX, WebAssembly SIMD) and per model size. The aim is to be faster
  than general engines, not only safe.
- **Everywhere.** Desktop, mobile, embedded and the browser.
- **Open.** Models come in as ONNX, including graphs with branches and skip connections. Missing operations can be
  added without forking.

## What takt is not

No training, no GPU or NPU, no dynamic shapes, no attempt to cover every ONNX operator. Models takt cannot run still
run through anira on the other engines.

## The name

*Takt time* is the fixed slot in which one unit of work has to be done. *Takt* is also the bar in music.

```{toctree}
:hidden:

design
quality
anira
community
prior-art
```
