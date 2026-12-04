// main.ts — entrypoint for "Sum up 4 December's world news in one image".
//
// The image is drawn once at build time by draw_image.py and stored in this
// repository as entry.png. At grade time this program only copies that file
// to $MAKEFUN_OUTPUT_DIR/entry.png. It draws nothing, uses no network and
// needs no fonts, so both runs write byte-identical output.
//
// Node 22, standard library only.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1_048_576; // 1 MiB
const MAX_SIDE = 1024;

// Minimal PNG header parse: width/height live in the IHDR chunk.
function pngSize(buf: Buffer): { width: number; height: number } {
  const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (buf.length < 33 || !buf.subarray(0, 8).equals(PNG_SIG)) {
    throw new Error("entry.png is not a PNG file");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk");
  }
  return {
    width: buf.readUInt32BE(16),
    height: buf.readUInt32BE(20),
  };
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url).pathname;

const stat = statSync(src);
if (stat.size > MAX_BYTES) {
  throw new Error(`entry.png is ${stat.size} bytes, over the 1 MiB limit`);
}
const { width, height } = pngSize(readFileSync(src));
if (width > MAX_SIDE || height > MAX_SIDE) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote ${join(outDir, "entry.png")} (${width}x${height}, ${stat.size} bytes)`);
