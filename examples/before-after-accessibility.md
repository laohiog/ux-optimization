# Before / After: Semantic Controls and Keyboard Access

## Before (problem code)

```html
<div class="toolbar">
  <div class="item" onclick="save()">Save</div>
  <div class="item muted" onclick="deleteItem()">Delete</div>
</div>
<div class="tabs">
  <div class="tab active" onclick="showTab('details')">Details</div>
  <div class="tab" onclick="showTab('history')">History</div>
</div>
<div id="details">Project details...</div>
<div id="history" hidden>History...</div>
```

## Problems

- Clickable `div` elements are not buttons and are not keyboard-operable by default.
- Active tab state is visual only and not exposed to assistive technology.
- Destructive action is not semantically distinct or confirmation-ready.
- Focus order and activation behavior depend on pointer interaction.
- Tab key navigates between tabs instead of using Arrow keys as expected by the WAI-ARIA Tabs pattern.

## After (fixed code)

```html
<div class="toolbar" aria-label="Project actions">
  <button type="button" onclick="save()">Save</button>
  <button type="button" class="danger" onclick="confirmDelete()">Delete</button>
</div>
<div class="tabs" role="tablist" aria-label="Project sections">
  <button id="tab-details" role="tab" aria-selected="true" aria-controls="details" tabindex="0">Details</button>
  <button id="tab-history" role="tab" aria-selected="false" aria-controls="history" tabindex="-1">History</button>
</div>
<section id="details" role="tabpanel" aria-labelledby="tab-details">Project details...</section>
<section id="history" role="tabpanel" aria-labelledby="tab-history" hidden>History...</section>
<script>
function save() {}
function confirmDelete() { window.confirm("Delete this project?"); }

document.querySelectorAll("[role='tab']").forEach((tab) => {
  tab.addEventListener("click", () => {
    for (const item of document.querySelectorAll("[role='tab']")) {
      item.setAttribute("aria-selected", "false");
      item.setAttribute("tabindex", "-1");
    }
    for (const panel of document.querySelectorAll("[role='tabpanel']")) panel.hidden = true;
    tab.setAttribute("aria-selected", "true");
    tab.setAttribute("tabindex", "0");
    document.querySelector(`#${tab.getAttribute("aria-controls")}`).hidden = false;
  });
});

document.querySelector("[role='tablist']").addEventListener("keydown", (e) => {
  const tabs = [...document.querySelectorAll("[role='tab']")];
  const index = tabs.indexOf(e.target);
  let next;
  if (e.key === "ArrowRight") next = tabs[(index + 1) % tabs.length];
  if (e.key === "ArrowLeft") next = tabs[(index - 1 + tabs.length) % tabs.length];
  if (next) { next.focus(); next.click(); }
});
</script>
```

## What Changed and Why

- Replaced clickable `div` elements with `<button>` so Tab, Enter, and Space work natively.
- Added toolbar and tablist labels to name control groups.
- Added `role="tab"`, `aria-selected`, and `aria-controls` so tab state is exposed.
- Replaced generic content `div`s with labelled tab panels.
- Routed Delete through `confirmDelete()` so the destructive path can require confirmation.
- Added Arrow key navigation and roving tabindex so the tab pattern matches WAI-ARIA Tabs design pattern.
