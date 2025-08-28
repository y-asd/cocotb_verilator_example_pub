TOPLEVEL_LANG ?= verilog
VERILOG_SOURCES = $(abspath ../rtl/top.v)
TOPLEVEL = top
MODULE = test_top

SIM = verilator
# 波形出力を有効化（--trace）
EXTRA_ARGS += --trace
# 波形ファイル名を指定（デフォルト: dump.vcd）
EXTRA_ARGS += --trace-fst --trace-structs

include $(shell cocotb-config --makefiles)/Makefile.sim
