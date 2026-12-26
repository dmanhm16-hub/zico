// The path tracer works the light out by itself; this file only holds the two switches it reads.
// LM.cut: lamps north of this z are dark. WET.kR: how wet the street is.
export const LM = { cut: { value: -99 } };
export const WET = { kR: { value: 0 } };
