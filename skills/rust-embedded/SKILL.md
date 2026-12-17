---
name: rust-embedded
description: "Develop Rust no_std firmware, HAL drivers, interrupts and resource-constrained targets. Skip browser WASM or ordinary server threads."
---

# Embedded in Rust

## Scope

Develop Rust no_std firmware, HAL drivers, interrupts and resource-constrained targets. For browser WASM or ordinary server threads, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Identify board, chip, target, toolchain, HAL, executor, linker script, memory map, panic behavior and supported atomics. Read peripheral documentation before hardware changes.
2. Separate pure logic from register access. Model exclusive hardware ownership with existing HAL types. Use fixed-capacity buffers with an explicit overflow policy if allocation is constrained.
3. Keep interrupt work bounded. Select synchronization compatible with core count, interrupt priorities and DMA. Check clock setup, watchdog, stack budget and timeout paths.

## Guardrails

Do not assume a critical section on one core excludes DMA or another core. Volatile accesses alone do not synchronize. Avoid flashing devices or altering fuses without explicit authorization.

When an interrupt produces data faster than the main loop consumes it, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Run host tests for pure logic, cross-build the exact target and inspect section sizes when tools permit. Distinguish simulator, board and compile-only evidence.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
