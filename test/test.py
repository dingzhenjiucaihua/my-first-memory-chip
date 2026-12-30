import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles

@cocotb.test()
async def test_project(dut):
    dut._log.info("Start 1-bit Memory Cell Test")
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # 1. 复位清零
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)
    assert dut.uo_out.value == 0

    # 2. 写入 '1' (ui_in[0]=we=1, ui_in[1]=data_in=1 -> 二进制 0b11 = 3)
    dut.ui_in.value = 3
    await ClockCycles(dut.clk, 2)
    assert (int(dut.uo_out.value) & 1) == 1

    # 3. 关闭写使能，验证数据保持为 '1' (we=0, data_in=0 -> 0)
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 3)
    assert (int(dut.uo_out.value) & 1) == 1

    # 4. 写入 '0' (we=1, data_in=0 -> 1)
    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 2)
    assert (int(dut.uo_out.value) & 1) == 0
