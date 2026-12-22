// The picture format of the film being drawn: 16:9 (1920x1080) or, for a film with "tall": true, 9:16 (1080x1920).
// One page draws one composition, so the player sets it before anything reads it.
export const FR = { W: 1920, H: 1080, tall: false };
export const setTall = (tall: boolean) => {
  FR.tall = tall;
  FR.W = tall ? 1080 : 1920;
  FR.H = tall ? 1920 : 1080;
};
