from amaranth import Elaboratable, Module, Signal
from amaranth.sim import Simulator
from amaranth.back import verilog


class AndGate(Elaboratable):
    def __init__(self):
        self.a = Signal()
        self.b = Signal()
        self.y = Signal()

    def elaborate(self, platform):
        m = Module()
        m.d.comb += self.y.eq(self.a & self.b)
        return m


if __name__ == "__main__":
    dut = AndGate()

    # --- Simulation to VCD ---
    sim = Simulator(dut)

    async def tb(ctx):
        for a in [0, 1]:
            for b in [0, 1]:
                ctx.set(dut.a, a)
                ctx.set(dut.b, b)
                await ctx.delay(1e-3)
                print(f"a={a}, b={b}, y={ctx.get(dut.y)}")

    sim.add_testbench(tb)
    with sim.write_vcd("and_gate.vcd", traces=[dut.a, dut.b, dut.y]):
        sim.run()

    # --- Generate clean, minimal Verilog ---
    with open("and_gate.v", "w") as f:
        f.write(
            verilog.convert(
                dut,
                ports=[dut.a, dut.b, dut.y],
                name="AndGate",  # module name
                strip_internal_attrs=True,  # remove (* … *) annotations
            )
        )
