// Scans public/content/<level>/unit-NN/ and writes public/content/index.json.
// Run automatically by `npm run dev` and `npm run build`.
import { readdirSync, readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('../public/content/', import.meta.url).pathname;
const units = [];
for (const level of readdirSync(root, { withFileTypes: true }).filter((d) => d.isDirectory())) {
  for (const u of readdirSync(join(root, level.name), { withFileTypes: true }).filter((d) => d.isDirectory() && d.name.startsWith('unit-'))) {
    const dir = join(root, level.name, u.name);
    if (!existsSync(join(dir, 'unit.json'))) continue;
    const meta = JSON.parse(readFileSync(join(dir, 'unit.json'), 'utf8'));
    const classes = readdirSync(dir)
      .filter((f) => /^class-\d+\.json$/.test(f))
      .sort()
      .map((f) => {
        const c = JSON.parse(readFileSync(join(dir, f), 'utf8'));
        return { n: parseInt(f.slice(6, 8), 10), title: c.title, minutes: c.estimatedMinutes ?? 45 };
      });
    units.push({ level: level.name, unit: parseInt(u.name.slice(5), 10), title: meta.title, summary: meta.summary, canDo: meta.canDo || [], classes });
  }
}
writeFileSync(join(root, 'index.json'), JSON.stringify({ units }, null, 1));
console.log(`content index: ${units.length} units`);
