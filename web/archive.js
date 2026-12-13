"use strict";

const movie = document.querySelector("#movie");
const player = document.querySelector("#player");
const toggle = document.querySelector("#toggle");
const restart = document.querySelector("#restart");
const seek = document.querySelector("#seek");
const elapsed = document.querySelector("#elapsed");
const duration = document.querySelector("#duration");
const save = document.querySelector("#save");
const statusLine = document.querySelector("#media-status");
const grid = document.querySelector("#scene-grid");
const pieceSource = document.querySelector("#scene-source");
const filters = [...document.querySelectorAll("[data-filter]")];
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
const media = (piece, extension) => `media/${piece.id}.${extension}`;

let catalog = [];
let current = 0;
let filter = "All";
let cue = 0;
let hasError = false;
let interrupted = false;
let mediaRequest;
let movieUrl;

function timecode(seconds) {
  const full = Math.floor(seconds || 0);
  return `${Math.floor(full / 60)}:${String(full % 60).padStart(2, "0")}`;
}

function updateControls() {
  const total = Number.isFinite(movie.duration) ? movie.duration : 8;
  seek.max = total;
  seek.value = movie.currentTime;
  seek.setAttribute("aria-valuetext", `${movie.currentTime.toFixed(1)} of ${total.toFixed(1)} seconds`);
  elapsed.textContent = timecode(movie.currentTime);
  duration.textContent = timecode(total);
  const title = movie.paused ? "Play animation" : "Pause animation";
  toggle.setAttribute("aria-label", title);
  toggle.title = title;
  toggle.firstElementChild.classList.toggle("playing", !movie.paused);
  toggle.disabled = hasError || !movie.videoWidth;
  restart.disabled = hasError || !movie.videoWidth;
  seek.disabled = restart.disabled;
}

function visiblePieces() {
  if (filter === "All") return catalog;
  return catalog.filter(piece => filter === "2026" ? piece.era === filter : piece.category === filter);
}

function showMediaError() {
  hasError = true;
  statusLine.textContent = "The animation could not load. The still is available to save.";
  statusLine.hidden = false;
  updateControls();
}

async function loadMovie(piece) {
  mediaRequest?.abort();
  mediaRequest = new AbortController();
  const { signal } = mediaRequest;
  movie.pause();
  movie.poster = media(piece, "png");
  movie.removeAttribute("src");
  movie.load();
  if (movieUrl) URL.revokeObjectURL(movieUrl);
  movieUrl = undefined;
  cue = piece.poster;
  updateControls();
  try {
    // All the loops are small. A local URL makes seeking work on static hosts
    // and local development servers that do not support HTTP range requests.
    const response = await fetch(media(piece, "mp4"), { signal });
    if (!response.ok) throw new Error(`Animation returned ${response.status}`);
    const file = await response.blob();
    if (signal.aborted) return;
    movieUrl = URL.createObjectURL(file);
    movie.src = movieUrl;
    if (!reduceMotion.matches) movie.play().catch(updateControls);
  } catch (error) {
    if (!signal.aborted) showMediaError();
  }
}

function showArtwork(index, { jump = false, focus = false } = {}) {
  const next = (index + catalog.length) % catalog.length;
  const piece = catalog[next];
  if (!piece) return;
  if (next !== current || !mediaRequest) {
    current = next;
    hasError = false;
    statusLine.hidden = true;
    document.documentElement.style.setProperty("--scene-accent", piece.accent);
    document.querySelector("#scene-index").textContent = `${String(current + 1).padStart(2, "0")} / ${catalog.length}`;
    document.querySelector("#scene-category").textContent = piece.category;
    document.querySelector("#scene-era").textContent = piece.location ?? piece.era;
    document.querySelector("#scene-title").textContent = piece.title;
    document.querySelector("#scene-summary").textContent = piece.description;
    document.querySelector("#scene-inspiration").textContent = piece.inspiration;
    document.querySelector("#scene-technique").textContent = piece.technique;
    document.querySelector("#scene-text").href = media(piece, "txt");
    pieceSource.hidden = !piece.source;
    if (piece.source) {
      pieceSource.href = piece.source;
      pieceSource.firstChild.textContent = (piece.reference ?? piece.meme) + " ";
    }
    document.querySelector("#scene-details").open = false;
    movie.setAttribute("aria-label", `${piece.title} animation`);
    loadMovie(piece);
    for (const card of grid.children) {
      card.setAttribute("aria-current", String(card.dataset.piece === piece.id));
    }
  }

  if (jump) {
    player.scrollIntoView({ block: "start" });
    if (focus) player.focus({ preventScroll: true });
  }
}

function markupCard(piece) {
  const card = document.createElement("button");
  card.type = "button";
  card.className = "scene-card";
  card.dataset.piece = piece.id;
  card.style.setProperty("--card-accent", piece.accent);
  card.setAttribute("aria-current", String(piece.id === catalog[current]?.id));

  const art = new Image(896, 500);
  art.src = media(piece, "png");
  art.loading = "lazy";
  art.decoding = "async";
  art.alt = "";

  const copy = document.createElement("span");
  copy.className = "card-copy";
  const meta = document.createElement("span");
  meta.className = "card-data";
  const era = document.createElement("span");
  era.textContent = piece.location ?? piece.era;
  const category = document.createElement("span");
  category.textContent = piece.category;
  meta.append(era, category);
  const title = document.createElement("span");
  title.className = "card-title";
  title.textContent = piece.title;
  copy.append(meta, title);
  card.append(art, copy);
  return card;
}

function updateGrid() {
  const pieces = visiblePieces();
  grid.replaceChildren(...pieces.map(markupCard));
  document.querySelector("#piece-count").textContent = `${pieces.length} ${pieces.length === 1 ? "WORK" : "WORKS"}`;
}

function download(url, filename) {
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = filename;
  document.body.append(anchor);
  anchor.click();
  anchor.remove();
}

movie.addEventListener("loadedmetadata", () => {
  movie.currentTime = movie.duration * cue;
  updateControls();
});
for (const event of ["play", "pause", "timeupdate", "seeked"]) {
  movie.addEventListener(event, updateControls);
}
movie.addEventListener("error", showMediaError);

toggle.addEventListener("click", () => {
  if (movie.paused) movie.play().catch(() => updateControls());
  else movie.pause();
});
restart.addEventListener("click", () => { movie.currentTime = 0; });
seek.addEventListener("input", () => { movie.currentTime = Number(seek.value); });
save.addEventListener("click", () => {
  const piece = catalog[current];
  if (!piece) return;
  const fallback = () => download(media(piece, "png"), `${piece.id}.png`);
  if (movie.readyState < 2) {
    fallback();
    return;
  }

  const canvas = document.createElement("canvas");
  canvas.width = movie.videoWidth;
  canvas.height = movie.videoHeight;
  canvas.getContext("2d").drawImage(movie, 0, 0);
  canvas.toBlob(blob => {
    if (!blob) {
      fallback();
      return;
    }
    const url = URL.createObjectURL(blob);
    download(url, `${piece.id}-frame.png`);
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }, "image/png");
});

document.querySelector("#previous").addEventListener("click", () => showArtwork(current - 1));
document.querySelector("#next").addEventListener("click", () => showArtwork(current + 1));
player.addEventListener("keydown", event => {
  if (event.target === seek || !["ArrowLeft", "ArrowRight"].includes(event.key)) return;
  event.preventDefault();
  showArtwork(current + (event.key === "ArrowRight" ? 1 : -1));
});

grid.addEventListener("click", event => {
  const card = event.target.closest("[data-piece]");
  if (card) showArtwork(catalog.findIndex(piece => piece.id === card.dataset.piece), { jump: true, focus: true });
});
for (const button of filters) {
  button.addEventListener("click", () => {
    filter = button.dataset.filter;
    for (const item of filters) item.setAttribute("aria-pressed", String(item === button));
    updateGrid();
  });
}

document.querySelector("#shuffle").addEventListener("click", () => {
  const candidates = visiblePieces().filter(piece => piece !== catalog[current]);
  if (candidates.length === 0) return;
  const selected = candidates[Math.floor(Math.random() * candidates.length)];
  showArtwork(catalog.indexOf(selected), { jump: true, focus: true });
});

document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    interrupted = !movie.paused;
    movie.pause();
  } else if (interrupted && !reduceMotion.matches) {
    interrupted = false;
    movie.play().catch(() => updateControls());
  }
});
reduceMotion.addEventListener("change", event => {
  if (event.matches) movie.pause();
});

fetch("catalog.json")
  .then(response => {
    if (!response.ok) throw new Error(`Catalog returned ${response.status}`);
    return response.json();
  })
  .then(pieces => {
    catalog = pieces;
    showArtwork(catalog.findIndex(piece => piece.id === player.dataset.featured));
    updateGrid();
  })
  .catch(error => {
    console.error(error);
    statusLine.textContent = "The collection could not load. Use the download link to open a local copy.";
    statusLine.hidden = false;
    hasError = true;
    updateControls();
  });
