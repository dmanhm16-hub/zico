// The sets of the other stories, each with a world of its own names, so that nothing gets mixed up. W.S.food.king is the broccoli, W.S.dreams.whale the whale, and so on.
import { addDreams } from './dreams.js';
import { addFood } from './food.js';
import { addStatues } from './statues.js';
import { addTrain } from './train.js';
import { addWinter } from './winter.js';
import { addToys } from './toys.js';
import { addMarket } from './market.js';
import { addPage } from './page.js';
export function addAll(W, scene) {
  W.boy = W.mkNico();
  W.S = {}; for (const [n, f] of [['dreams', addDreams], ['food', addFood], ['statues', addStatues], ['train', addTrain], ['winter', addWinter], ['toys', addToys], ['market', addMarket]]) { const U = W.S[n] = Object.create(W); try { f(U, scene); } catch (e) { e.message = n + ': ' + e.message; throw e; } if (Object.hasOwn(U, 'things') && U.things !== W.things) W.things.push(...U.things); if (Object.hasOwn(U, 'people')) W.people.push(...U.people.filter(q => !W.people.includes(q))); if (Object.hasOwn(U, 'extra')) W.extra.push(...U.extra.filter(q => !W.extra.includes(q))); }
  addPage(W, scene);
}
