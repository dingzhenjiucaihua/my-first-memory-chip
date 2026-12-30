import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles

@cocotb.test()
async def test_project(dut):
    dut._log.info("Start 64-bit HBM Channel Memory Array Test")
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # 1. 上电复位清空全部 64-bit 存储阵列
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)

    # 2. 向全部 8 个 Bank 地址（共 64-bit）连续并发写入不同的 8-bit 测试数据
    test_patterns = [0xA5, 0x5A, 0x12, 0x34, 0x78, 0x9C, 0xF0, 0x0F]
    for addr in range(8):
        val = test_patterns[addr]
        low_nibble = val & 0x0F
        high_nibble = (val >> 4) & 0x0F
        # ui_in: [7:4]=低4位数据, [3:1]=Bank地址, [0]=写使能we(1)
        dut.ui_in.value = (low_nibble << 4) | (addr << 1) | 1
        # uio_in: [7:4]=高4位数据
        dut.uio_in.value = (high_nibble << 4)
        await ClockCycles(dut.clk, 1)

    # 3. 关闭写使能 (we=0)，逐个地址回读验证全部 64-bit 数据是否准确保持
    dut.uio_in.value = 0
    for addr in range(8):
        dut.ui_in.value = (addr << 1) | 0  # we = 0
        await ClockCycles(dut.clk, 2)
        read_val = int(dut.uo_out.value)
        assert read_val == test_patterns[addr], f"Bank {addr} mismatch: expected {hex(test_patterns[addr])}, got {hex(read_val)}"
