import { z } from "zod";

const schema = z.object({
  RS232: z.string().min(1),
  RS485: z.string().optional(),
});

export const env = schema.parse(process.env);
