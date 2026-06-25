# Before / After: Loading, Error, and Empty States

## Before (problem code)

```html
<section>
  <h2>Projects</h2>
  <ul id="projects"></ul>
</section>
<script>
const list = document.querySelector("#projects");

fetch("/api/projects")
  .then((res) => res.json())
  .then((projects) => {
    list.innerHTML = projects
      .map((project) => `<li>${project.name}</li>`)
      .join("");
  });
</script>
```

## Problems

- The page is blank while data loads, so users cannot tell whether work is happening.
- Network failure has no visible recovery path.
- An empty project list looks identical to a loading failure.
- Retry requires a manual refresh and may lose surrounding context.

## After (fixed code)

```html
<section aria-busy="true">
  <h2>Projects</h2>
  <div id="status">Loading projects...</div>
  <ul id="projects"></ul>
</section>
<style>
  .skeleton { color: #6b7280; animation: pulse 1.5s ease-in-out infinite; }
  @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
  #retry { margin-left: 0.5rem; }
</style>
<script>
const section = document.querySelector("section");
const status = document.querySelector("#status");
const list = document.querySelector("#projects");

async function loadProjects() {
  section.setAttribute("aria-busy", "true");
  status.innerHTML = "<span class='skeleton'>Loading projects...</span>";
  list.innerHTML = "";
  try {
    const res = await fetch("/api/projects");
    if (!res.ok) throw new Error("Request failed");
    const projects = await res.json();
    status.textContent = projects.length ? "" : "No projects yet. Create one to get started.";
    list.innerHTML = projects.map((project) => `<li>${project.name}</li>`).join("");
  } catch {
    status.innerHTML = "Projects could not load. <button id='retry'>Retry</button>";
    document.querySelector("#retry").addEventListener("click", loadProjects);
  } finally {
    section.setAttribute("aria-busy", "false");
  }
}
loadProjects();
</script>
```

## What Changed and Why

- Added `aria-busy` and a status region so loading is explicit.
- Added a skeleton placeholder that communicates progress without blocking content.
- Split empty state from error state so absence and failure are not conflated.
- Added an inline Retry button so recovery does not depend on page refresh.
- Cleared stale list content before loading to avoid showing old data as current.
- Added skeleton animation CSS so the loading indicator is visible without external dependencies.
