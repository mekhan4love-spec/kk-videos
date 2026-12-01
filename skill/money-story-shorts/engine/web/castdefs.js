// London, 1720
export const NEWTON = { top: "#6e2a2a", cravat: "#f4efe4", vest: "#c9a24a", buttons: "#e8c45a", coatTrim: "#8a3a36", shorts: "#3a2a22", stockings: "#ebe7de", boots: "#2a1e18", wig: "#e9e3d6", skin: "#f1c9a6" };
export const TRADER = (v) => {
  const coats = ["#2f4f7a", "#4a6a3a", "#7a5a2a", "#5a2f5a", "#2f6a6a", "#8a4a2a"], wigs = ["#d8d2c6", "#c9b8a0", "#e6e0d4", "#9a8a78"];
  const skins = ["#f1c9a6", "#e8b48c", "#f5d2b0", "#d9a27a"];
  return { top: coats[v % 6], cravat: "#f1ece0", buttons: "#d8c070", shorts: "#2e2a2a", stockings: v % 2 ? "#e6e2d8" : "#cfc8bc", boots: "#221a16", wig: wigs[v % 4], hat: "tricorn", skin: skins[v % 4], moustache: v % 3 === 1 ? "#5a3a24" : undefined };
};
