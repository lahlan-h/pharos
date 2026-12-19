import { env } from "./env";

import { Plc, readModbusTable } from "@pharos/plc";

async function main(): Promise<void> {
  const plc = new Plc();

  while (true) {
    try {
      const [state] = await readModbusTable(env.RS232, "holdingRegisters", 2, 1);
      console.log("PLC answered, state is: ", state);
    } catch {
      console.log("PLC experienced some kind of error");
    }
    await new Promise((resolve) => setTimeout(resolve, 1000));
  }
}

await main().catch((error) => {
  console.error(error);
  process.exit(1);
});
