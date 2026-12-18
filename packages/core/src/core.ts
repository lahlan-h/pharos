import { Plc } from "@pharos/plc";
import type { Mode, Network } from "@pharos/types";

export class Core {
  private mode: Mode = "connecting";
  private network: Network = "student";

  private readonly plc: Plc;

  constructor(plc: Plc) {
    this.plc = plc;
  }
}
