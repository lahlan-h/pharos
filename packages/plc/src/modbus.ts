import type { ModbusTable } from "./st-program";
import { execFile } from "node:child_process";
import { promisify } from "node:util";

const FUNCTION_CODE_BY_MODBUS_TABLE: Record<ModbusTable, string> = {
  coils: "0",
  discreteInputs: "1",
  inputRegisters: "3",
  holdingRegisters: "4",
};

// The settings of the PLC firmware's Modbus slave: RTU, 57600 baud, no parity, slave 1.
// -0 counts slots from 0, -1 reads once and stops, -o 0.3 gives up after 0.3 s, -q prints only the values.
const MBPOLL_SETTINGS = ["-m", "rtu", "-b", "57600", "-P", "none", "-a", "1", "-0", "-1", "-o", "0.3", "-q"];

const runCommand = promisify(execFile);

/**
 * Reads values from a PLC's Modbus table using mbpoll.
 * Parses output in the format `[slot]: <value>` into a number array.
 */
export async function readModbusTable(serialPortPath: string, modbusTable: ModbusTable, startAddress: number, valueCount: number): Promise<number[]> {
  const mbpollType = FUNCTION_CODE_BY_MODBUS_TABLE[modbusTable];
  const whatToRead = ["-t", mbpollType, "-r", String(startAddress), "-c", String(valueCount)];
  const { stdout } = await runCommand("mbpoll", [...MBPOLL_SETTINGS, ...whatToRead, serialPortPath]);

  // Example: [2]: 2
  const values = [...stdout.matchAll(/^\[\d+\]:\s+(\d+)/gm)].map((match) => Number(match[1]));
  if (values.length !== valueCount) throw new Error(`mbpoll printed ${values.length} values, not ${valueCount}: ${stdout}`);

  return values;
}
