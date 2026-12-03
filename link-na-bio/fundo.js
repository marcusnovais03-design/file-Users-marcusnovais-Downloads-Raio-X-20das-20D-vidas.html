// Partículas douradas sutis no fundo (usado nas duas páginas)
(() => {
  const cv = document.getElementById("bg"); if (!cv) return;
  const ctx = cv.getContext("2d"); let W, H, pts;
  const init = () => {
    W = cv.width = innerWidth; H = cv.height = innerHeight;
    pts = Array.from({length: Math.min(60, W / 12)}, () => ({
      x: Math.random() * W, y: Math.random() * H,
      vx: (Math.random() - .5) * .25, vy: (Math.random() - .5) * .25
    }));
  };
  init(); addEventListener("resize", init);
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  (function draw() {
    ctx.clearRect(0, 0, W, H);
    pts.forEach((p, a) => {
      p.x = (p.x + p.vx + W) % W; p.y = (p.y + p.vy + H) % H;
      ctx.fillStyle = "rgba(212,175,106,.55)"; ctx.fillRect(p.x, p.y, 1.6, 1.6);
      for (let b = a + 1; b < pts.length; b++) {
        const q = pts[b], d = Math.hypot(p.x - q.x, p.y - q.y);
        if (d < 110) {
          ctx.strokeStyle = `rgba(212,175,106,${.12 * (1 - d / 110)})`;
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
        }
      }
    });
    requestAnimationFrame(draw);
  })();
})();
