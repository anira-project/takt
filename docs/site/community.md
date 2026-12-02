# Community

Many small audio companies write their own closed engine. takt is meant to be the place where that work is shared.

## Contributing a layer

Contributions come in steps:

1. **Reference.** A plain implementation with tests. Usable everywhere from day one.
2. **Portable optimisation.** Faster on all platforms.
3. **Architecture-specific kernels.** Where profiling shows they pay off.

Custom layers can be registered from a separate library, without forking takt. Every layer gets tests and benchmarks
automatically.

## Maintenance

Reviews and decision rules are written down, so takt does not depend on a few people.

## Licence

Apache-2.0, as anira.
