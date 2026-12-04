// Seismic Observatory Almanac — Thursday 3 December 2026 news image.
// The rendered picture sits beside this file; copy it to the output path.
// 66 stories: 30 drawn scenes across 6 continents plus 36 dateline briefs.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const destDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(destDir, { recursive: true });
const png = readFileSync(join(here, "entry.png"));
if (png.length > 1048576) throw new Error(`entry.png is ${png.length} bytes, over the 1 MiB cap`);
writeFileSync(join(destDir, "entry.png"), png);
console.log(`wrote ${png.length} bytes to ${join(destDir, "entry.png")}`);
