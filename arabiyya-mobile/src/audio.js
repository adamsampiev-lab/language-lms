// Audio: plays a recorded file when one exists, otherwise a synthetic Arabic voice (if the device has
// one), otherwise reports "coming soon". Recordings go in public/audio/<key>.mp3 and are listed in
// public/audio/manifest.json, so adding audio later needs no code change.
import { stripMarks } from './script';
/** File key for an Arabic text: same text → same file, marks and punctuation ignored. */
export function audioKey(ar) {
    const s = stripMarks(ar).replace(/[^ء-ي0-9 ]/g, '').trim();
    let h = 2166136261;
    for (const c of s)
        h = Math.imul(h ^ c.codePointAt(0), 16777619);
    return (h >>> 0).toString(36);
}
let manifest = null;
const manifestReady = fetch('audio/manifest.json')
    .then((r) => (r.ok ? r.json() : []))
    .then((keys) => (manifest = new Set(keys)))
    .catch(() => (manifest = new Set()));
let arVoice;
function findVoice() {
    if (!('speechSynthesis' in window))
        return null;
    const vs = speechSynthesis.getVoices();
    return vs.find((v) => v.lang.toLowerCase().startsWith('ar')) ?? null;
}
if ('speechSynthesis' in window) {
    arVoice = findVoice();
    speechSynthesis.onvoiceschanged = () => (arVoice = findVoice());
}
export async function sourceFor(ar) {
    await manifestReady;
    if (manifest?.has(audioKey(ar)))
        return 'file';
    return arVoice ? 'synth' : 'none';
}
let current = null;
/** Plays the text; resolves when playback ends. */
export async function play(ar, rate = 1) {
    const src = await sourceFor(ar);
    current?.pause();
    if ('speechSynthesis' in window)
        speechSynthesis.cancel();
    if (src === 'file') {
        current = new Audio(`audio/${audioKey(ar)}.mp3`);
        current.playbackRate = rate;
        await new Promise((res) => {
            current.onended = () => res();
            current.onerror = () => res();
            current.play().catch(() => res());
        });
    }
    else if (src === 'synth' && arVoice) {
        const u = new SpeechSynthesisUtterance(stripMarks(ar) === ar ? ar : ar);
        u.voice = arVoice;
        u.lang = arVoice.lang;
        u.rate = 0.85 * rate;
        await new Promise((res) => {
            u.onend = () => res();
            u.onerror = () => res();
            speechSynthesis.speak(u);
        });
    }
    return src;
}
export function stopAudio() {
    current?.pause();
    if ('speechSynthesis' in window)
        speechSynthesis.cancel();
}
