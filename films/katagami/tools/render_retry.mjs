// Film-local renderer (this film only; the library's core/render/video.mjs is unchanged).
// Same output as video.mjs (JPEG screenshots → libx264 crf 14 segments → lossless concat), but when the browser fails a
// screenshot ("Unable to capture screenshot", seen intermittently with the film-clip scenes), the worker reopens its browser
// and carries on from the frame that failed, in a new segment. The segments are joined in order at the end.
//   node films/<name>/tools/render_retry.mjs <film dir> [--fps 30] [--workers 3] --out <video.mp4>
// Run from the Lemo-Opuscar library folder (LIB) so the import below resolves.
import fs from 'fs'; import path from 'path'; import { spawn, execFileSync } from 'child_process';
const LIB = process.env.LIB || path.join(process.env.HOME, 'lemo-opuscar');
const { openDemo } = await import(path.join(LIB, 'core/render/page.mjs'));
const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const dir = path.resolve(args[0]), FPS = +opt('--fps', 30), WK = +opt('--workers', 3), out = path.resolve(opt('--out'));
const segDir = out + '.segs'; fs.rmSync(segDir, { recursive: true, force: true }); fs.mkdirSync(segDir, { recursive: true });
const probe = await openDemo(dir, { w: 1920, h: 1080, q: '' }); const DUR = await probe.page.evaluate(() => window.DUR); await probe.browser.close();
const TOTAL = Math.round(DUR * FPS), per = Math.ceil(TOTAL / WK), t0 = Date.now(), segs = [];
const encoder = name => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', name], { cwd: segDir, stdio: ['pipe', 'inherit', 'inherit'] });
await Promise.all([...Array(WK)].map(async (_, w) => {
  const a = w * per, b = Math.min(TOTAL, a + per); let f = a, part = 0, tries = 0;
  while (f < b) {
    const name = `seg_${String(w).padStart(2, '0')}_${String(part).padStart(3, '0')}.mp4`; segs.push(name);
    const ff = encoder(name); const closed = new Promise(r => ff.on('close', r));
    let browser = null, page = null, n = 0;
    try {
      ({ browser, page } = await openDemo(dir, { w: 1920, h: 1080, q: '' }));
      for (; f < b; f++, n++) {
        await page.evaluate(t => window.render(t), f / FPS);
        const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
        if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
        if ((f - a) % 300 === 0) console.log(`w${w} ${f - a}/${b - a}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
      }
    } catch (e) {
      tries++; console.log(`w${w} frame ${f} (${(f / FPS).toFixed(2)} s): ${String(e.message || e).split('\n')[0]} → reopening (${tries})`);
      if (tries > 30) { console.error('too many retries'); process.exit(1); }
    }
    ff.stdin.end(); const code = await closed; try { await browser?.close(); } catch {}
    if (code !== 0) { console.error(`ffmpeg failed for ${name}`); process.exit(1); }
    if (n === 0) { segs.splice(segs.indexOf(name), 1); fs.rmSync(path.join(segDir, name), { force: true }); }
    part++;
  }
}));
const list = segs.sort().map(s => `file '${s}'`).join('\n'); fs.writeFileSync(path.join(segDir, 'list.txt'), list + '\n');
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', out], { cwd: segDir, stdio: 'inherit' });
fs.rmSync(segDir, { recursive: true, force: true });
console.log(`✓ ${out}  ${TOTAL} frames  ${((Date.now() - t0) / 1000).toFixed(0)} s`);
process.exit(0); // openDemo leaves a server handle open; exit explicitly
