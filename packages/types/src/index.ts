/**
 * PLC Types
 */
export type PlcStatus = "no_program" | "offline" | "online" | "flashing";

export interface PlcState {
  status: PlcStatus;
  programName: string | null;
  variableValuesByName: Record<string, boolean | number>;
}

/**
 * Pi Types
 */
export type Mode = "connecting" | "monitoring" | "building" | "flashing" | "error";
export type Network = "student" | "staff";
