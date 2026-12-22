import React from "react";
import { Composition } from "remotion";
import { EpisodeFilm, FPS } from "./Episode";
import type { Episode } from "./Episode";
import { EPISODES } from "./episodes";

const Film: React.FC<{ id: string }> = ({ id }) => <EpisodeFilm ep={EPISODES.find((e) => e.id === id) as Episode} />;
/** one composition per episode, id EP-<episode id> */
export const SeriesCompositions: React.FC = () => (
  <>
    {EPISODES.map((e) => (
      <Composition key={e.id} id={`EP-${e.id.replace(/_/g, "-")}`} component={Film} durationInFrames={Math.round(e.len * FPS)} fps={FPS} width={e.tall ? 1080 : 1920} height={e.tall ? 1920 : 1080} defaultProps={{ id: e.id }} />
    ))}
  </>
);
