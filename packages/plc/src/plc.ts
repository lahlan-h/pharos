import type { PlcState } from "@pharos/types";

export class Plc {
  private state: PlcState = {
    status: "no_program",
    programName: null,
    variableValuesByName: {},
  };

  getState(): PlcState {
    return this.state;
  }
}
