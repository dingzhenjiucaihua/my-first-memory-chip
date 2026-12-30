<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

This project implements a synchronous 1-bit D-Flip-Flop memory cell with write-enable (`we`) control.
When `ena` and `we` (`ui_in[0]`) are high on a rising edge of `clk`, the input bit `data_in` (`ui_in[1]`) is latched into internal storage and driven onto `uo_out[0]`. When `we` is low, the stored bit is retained across clock cycles.

## How to test

1. Assert `rst_n` low to clear the stored bit to `0`, then release `rst_n` high and set `ena` high.
2. Set `ui_in[0]` (`we`) = `1` and `ui_in[1]` (`data_in`) = `1`, and apply a clock pulse; verify `uo_out[0]` transitions to `1`.
3. Set `ui_in[0]` (`we`) = `0` and `ui_in[1]` = `0`, and apply clock pulses; verify `uo_out[0]` remains `1`.
4. Set `ui_in[0]` (`we`) = `1` and `ui_in[1]` = `0`, and apply a clock pulse; verify `uo_out[0]` returns to `0`.

## External hardware

No external hardware required.
