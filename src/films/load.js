// node src/films/load.js <name> -> score as JSON; import { film } for the renderer
import { readdirSync } from 'node:fs'; import { make } from './story.js';
export const ALL = {}; for (const f of readdirSync(new URL('./list/', import.meta.url)).sort()) if (f.endsWith('.js')) Object.assign(ALL, (await import(`./list/${f}`)).default);
export const film = n => { if (!ALL[n]) throw new Error('no film ' + n); return make(n, ALL[n]); };
if (process.argv[1]?.endsWith('films/load.js')) { const [, , n, w] = process.argv; if (n === 'all') console.log(Object.keys(ALL).join(' ')); else if (w === 'bpm') console.log(ALL[n].bpm); else console.log(JSON.stringify(film(n).score)); }
