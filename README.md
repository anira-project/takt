# takt

A real-time safe inference engine for speech and audio models: it runs on the audio thread, sample by sample, natively
and in the browser.

**Status: concept.** There is no code yet. This README is the plan as of 28 Nov 2026. The earlier hop-based concept is
kept in [`docs/archive/PROPOSAL-2026-11-15.md`](docs/archive/PROPOSAL-2026-11-15.md) as a source of ideas; where the
two disagree, this file wins.

The name: *takt time* is the fixed slot in which one unit of work has to be finished, and *Takt* is the bar in music.

## Why

Most inference engines are not real-time safe: they allocate, lock or start threads while they compute. Audio
software therefore moves inference to extra threads, which is what [anira](https://github.com/anira-project/anira)
does. In many places that is not possible:

- **Browser.** Threads in WebAssembly need `SharedArrayBuffer`, which needs cross-origin isolation (COOP/COEP). Large
  web apps that embed third-party content cannot set those headers, and Web Workers get no real-time priority anyway.
  BigBlueButton keeps multithreading off for exactly this reason; BigBlueBetterAudio therefore still ships RNNoise.
- **Embedded and weak hardware.** Few cores, no spare threads, tight memory.
- **Hosts that want everything on one thread** and a deterministic run time.

RNNoise is so widespread because it is hand-written C that runs efficiently on the audio thread. takt aims at that
efficiency for any supported model, without new hand-written code per model.

## What

- **Real-time safe.** Computation order and memory are planned when the model is loaded. After that: no allocation,
  no lock, no system call, no extra thread. Deterministic run time.
- **Sample by sample.** With every incoming sample, takt computes every partial result that is already possible.
  Internally it may bundle work into blocks or hops for SIMD efficiency; the time axis stays per sample, so load is
  spread evenly instead of peaking at the end of a block.
- **Fast.** Own kernels per processor architecture and model shape: SSE, AVX, NEON, WebAssembly SIMD, plus a scalar
  reference. The goal is not only real-time safety but more speed than general-purpose engines, by specialising in
  audio models.
- **Everywhere.** Desktop, mobile, embedded, and the browser (WebAssembly, AudioWorklet).
- **ONNX.** Models come from PyTorch via ONNX, with a deterministic conversion.
- **Focused.** First a set of widely used operations, driven by one concrete model: DeepFilterNet (noise
  suppression). The operation set is built so others can add missing operations or model-specific optimisations.

Not goals: training, GPU/NPU, dynamic shapes, covering every ONNX operator.

## anira

takt has no dependency on anira and is usable on its own. In anira it becomes an additional backend that sets
`ANIRA_ENGINE_FLAG_REALTIME_SAFE`; with anira's planned inline execution (v3 roadmap, PR 4b) anira can then run it on
the driving thread without spawning threads. Models or operations takt does not support fall back to anira's other
engines (ONNX Runtime, LibTorch, LiteRT, ExecuTorch).

takt does not replace anira: anira stays the solution with extra threads, takt covers environments where only one
thread is possible.

## Quality

- RealtimeSanitizer (`[[clang::nonblocking]]`) in CI; zero allocations per call.
- Every optimised kernel tested against the scalar reference and against PyTorch output.
- Benchmarks of latency, CPU load and energy, published openly.

## Community

Small audio companies contribute operations instead of each writing a closed engine of their own. A contribution
guide, templates and automatic checks should make adding an operation with tests a matter of hours.

## Licence

Apache-2.0, as anira.
