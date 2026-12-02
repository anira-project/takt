# Quality

Real-time safety and speed are claims. takt treats both as things to measure.

## Real-time safety

- Processing functions are marked `[[clang::nonblocking]]` and run under Clang's RealtimeSanitizer in CI.
- The bench counts allocations per call. Anything above zero fails.

## Correctness

- Every optimised kernel is tested against the scalar reference and against the output of the training framework.
- Parity is measured on long streams, not only on the first seconds. Errors in recurrent state show up late.

## Speed

- Timings report mean, median, p99 and maximum, not only the average.
- The bench can run with cold caches, as a plugin finds them in a real host. A tight loop with warm caches looks
  better than real use.
- Variants are timed interleaved, not one after another.
- Benchmarks against other engines are published openly.
