import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles

@cocotb.test()
async def test_project(dut):
    dut._log.info("Start 1-bit Memory Cell Test")
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # 1. Reset
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)
    assert dut.uo_out.value == 0

    # 2. Write '1' (ui_in[0]=we=1, ui_in[1]=data_in=1 -> 3)
    dut.ui_in.value = 3
    await ClockCycles(dut.clk, 2)
    assert (int(dut.uo_out.value) & 1) == 1

    # 3. Hold '1' when we=0
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 3)
    assert (int(dut.uo_out.value) & 1) == 1

    # 4. Write '0' (we=1, data_in=0 -> 1)
    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 2)
    assert (int(dut.uo_out.value) & 1) == 0
