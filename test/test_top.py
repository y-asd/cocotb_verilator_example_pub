import cocotb
from cocotb.triggers import RisingEdge, Timer
from cocotb.clock import Clock
import random

@cocotb.test()
async def test_addition(dut):
    """Simple test for addition with VCD dump"""
    # クロック生成（10ns周期）
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    # リセット
    dut.rst_n.value = 0
    dut.a.value = 0
    dut.b.value = 0
    await Timer(20, units="ns")
    dut.rst_n.value = 1

    # ランダムテスト
    for _ in range(5):
        a_val = random.randint(0, 255)
        b_val = random.randint(0, 255)
        dut.a.value = a_val
        dut.b.value = b_val
        await RisingEdge(dut.clk)
        assert dut.y.value.integer == (a_val + b_val) & 0xFF
