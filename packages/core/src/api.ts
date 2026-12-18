import { serveStatic } from "@hono/node-server/serve-static";
import { serve } from "@hono/node-server";
import { Hono } from "hono";

const app = new Hono();

export async function startApi(port: number): Promise<void> {
  serve({ fetch: app.fetch, port: port });
}
