# Error review

Recordings reviewed from Scheme B (loom not seen in training). Confidence = forest vote share.

## Groups

- **mild_slip**: 3 missed faults. Running speed 9.68-9.90 Hz, inside the range of healthy looms, although loom B-05 runs at about 10.16 Hz when normal.
- **faint_ticks**: 3 missed faults. Small extra ticks between beats, with much less 500-1000 Hz energy than is typical for bearing_wear.
- **slow_healthy_loom**: 7 correct but unsure. Healthy loom A-05 runs slightly slow (about 9.8 Hz) with a raised high-frequency noise floor.
- **unfamiliar_resonance**: 2 correct but unsure. Loom B-06 has a strong frame resonance near 170 Hz that other misaligned looms lack.

## Solve first

**mild_slip.** These are real faults (by the technician's label) reported as healthy with 99-100% of the vote, so nothing would prompt anyone to check. An idea to test: record each loom's healthy speed and use the drop from that baseline as a feature. Check the three labels with the technician too.

## Recordings

| recording_id | true | predicted (conf.) | group | what is visible, and likely cause |
|---|---|---|---|---|
| LV-0134 | belt_slip | normal (1.00) | mild_slip | Regular beat impacts, single strong peak at 9.90 Hz, flat high-frequency floor; looks healthy, only about 0.26 Hz below this loom's normal speed. |
| LV-0117 | belt_slip | normal (1.00) | mild_slip | Regular beat impacts, single strong peak at 9.88 Hz, flat high-frequency floor; looks healthy, only about 0.28 Hz below this loom's normal speed. |
| LV-0156 | belt_slip | normal (0.99) | mild_slip | Regular beat impacts, single strong peak at 9.68 Hz, flat high-frequency floor; looks healthy, only about 0.48 Hz below this loom's normal speed. |
| LV-0122 | bearing_wear | normal (0.59) | faint_ticks | Small thin spikes between the large beat impacts; 500-1000 Hz share only 9%, so it was outvoted as normal. |
| LV-0112 | bearing_wear | normal (0.58) | faint_ticks | Large ringing after each beat dominates (200-500 Hz share 71%); the ticks between beats are tiny and 500-1000 Hz share is 5%. |
| LV-0106 | bearing_wear | normal (0.57) | faint_ticks | Small evenly spaced ticks visible between beats, dwarfed by 1.4 g beat impacts; 500-1000 Hz share only 6%. |
| LV-0172 | normal | normal (0.43) | slow_healthy_loom | Clean beat with no extra ticks; peak at 9.80 Hz (slightly slow) and noisy floor, 5% of energy in 500-1000 Hz, so some trees vote for a fault. |
| LV-0144 | misalignment | misalignment (0.46) | unfamiliar_resonance | 20 Hz peak more than twice the 10 Hz peak (clear misalignment), but energy is piled around 170 Hz, unlike other misaligned looms. |
| LV-0091 | normal | normal (0.50) | slow_healthy_loom | Clean beat with no extra ticks; peak at 9.77 Hz (slightly slow) and noisy floor, 5% of energy in 500-1000 Hz, so some trees vote for a fault. |
| LV-0019 | normal | normal (0.51) | slow_healthy_loom | Clean beat with no extra ticks; peak at 9.77 Hz (slightly slow) and noisy floor, 6% of energy in 500-1000 Hz, so some trees vote for a fault. |
| LV-0069 | normal | normal (0.51) | slow_healthy_loom | Clean beat with no extra ticks; peak at 9.82 Hz (slightly slow) and noisy floor, 6% of energy in 500-1000 Hz, so some trees vote for a fault. |
| LV-0159 | normal | normal (0.54) | slow_healthy_loom | Clean beat with no extra ticks; peak at 9.76 Hz (slightly slow) and noisy floor, 5% of energy in 500-1000 Hz, so some trees vote for a fault. |
| LV-0098 | normal | normal (0.54) | slow_healthy_loom | Clean beat with no extra ticks; peak at 9.80 Hz (slightly slow) and noisy floor, 6% of energy in 500-1000 Hz, so some trees vote for a fault. |
| LV-0118 | misalignment | misalignment (0.55) | unfamiliar_resonance | Smooth 20 Hz oscillation with a strong 30 Hz peak; resonance near 170 Hz (36% of energy in 50-200 Hz) is unlike other misaligned looms. |
| LV-0033 | normal | normal (0.55) | slow_healthy_loom | Clean beat with no extra ticks; peak at 9.80 Hz (slightly slow) and noisy floor, 5% of energy in 500-1000 Hz, so some trees vote for a fault. |
