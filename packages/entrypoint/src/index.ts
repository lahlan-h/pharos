import { env } from "./env";
// some of the env variables like the RS485, RS232 serails by ID

import { Plc } from "@pharos/plc";
import { Core } from "@pharos/core";
// import { Display } from "@pharos/pim589"

/**
 * @pharos program entrypoint
 */
async function main(): Promise<void> {
  const plc = new Plc();
  // const display = new Display();

  const core = new Core(plc);
}

await main().catch((error) => {
  console.error(error);
  process.exit(1);
});
