// A 1940s wooden wheelchair, and the blanket that turns a standing paper doll into a seated one.
import React from "react";
import { M, boxG, torG } from "../inkbeat/core/kit";
import type { V3 } from "../inkbeat/types";

/** p is the point on the floor under the seat */
export const Wheelchair: React.FC<{ p: V3; yaw?: number; k?: number }> = ({ p, yaw = 0.5, k = 1 }) => (
  <group position={p} rotation={[0, yaw, 0]} scale={Math.max(0.001, k)}>
    <M g={boxG(0.84, 0.95, 0.06)} c="#7a5230" tex="wood" p={[0, 1.0, -0.32]} r={[-0.1, 0, 0]} />
    <M g={boxG(0.84, 0.08, 0.64)} c="#5a3a22" tex="wood" p={[0, 0.52, 0]} />
    <M g={boxG(0.6, 0.05, 0.3)} c="#5a3a22" tex="wood" p={[0, 0.14, 0.5]} />
    {[-0.5, 0.5].map((x) => (
      <group key={x}>
        <M g={torG(0.44, 0.035)} c="#1c1a20" p={[x, 0.46, -0.08]} r={[0, Math.PI / 2, 0]} />
        {[0, 1, 2].map((i) => <M key={i} g={boxG(0.015, 0.84, 0.015)} c="#a8a8b0" p={[x, 0.46, -0.08]} r={[(i * Math.PI) / 3, 0, 0]} />)}
        <M g={torG(0.12, 0.025)} c="#1c1a20" p={[x * 0.8, 0.14, 0.48]} r={[0, Math.PI / 2, 0]} />
        <M g={boxG(0.06, 0.05, 0.6)} c="#7a5230" tex="wood" p={[x * 0.88, 0.82, 0]} />
        <M g={boxG(0.04, 0.32, 0.04)} c="#a8a8b0" p={[x * 0.88, 0.66, 0.26]} />
      </group>
    ))}
  </group>
);
/** p is the floor point of the sitter */
export const LapBlanket: React.FC<{ p: V3; yaw?: number }> = ({ p, yaw = 0.25 }) => <M g={boxG(0.74, 0.46, 0.34)} c="#27304e" tex="plaster" p={[p[0], 0.4, p[2] + 0.24]} r={[-0.18, yaw, 0]} />;
