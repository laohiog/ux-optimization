# Before / After: Form Validation

## Before (problem code)

```html
<form id="signup">
  <label>Email <input id="email" name="email"></label>
  <label>Password <input id="password" name="password" type="password"></label>
  <button>Sign up</button>
</form>
<p id="message"></p>
<script>
const form = document.querySelector("#signup");
const message = document.querySelector("#message");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const res = await fetch("/signup", { method: "POST", body: data });
  if (!res.ok) {
    form.reset();
    message.textContent = "Something went wrong.";
  }
});
</script>
```

## Problems

- Validation failure clears every field, forcing repeated work.
- The global error does not name the fields that need attention.
- Inputs do not expose `aria-invalid` or related error text.
- Focus remains wherever it was, so keyboard and screen reader users may miss the failure.

## After (fixed code)

```html
<form id="signup" novalidate>
  <div id="error-summary" tabindex="-1" role="alert"></div>
  <label>Email <input id="email" name="email" aria-describedby="email-error"></label>
  <p id="email-error"></p>
  <label>Password <input id="password" name="password" type="password" aria-describedby="password-error"></label>
  <p id="password-error"></p>
  <button id="submit">Sign up</button>
</form>
<style>
  [aria-invalid="true"] { border-color: #b91c1c; }
  #error-summary:not(:empty) { color: #b91c1c; padding: 0.5rem; margin-bottom: 0.5rem; }
  #email-error:not(:empty), #password-error:not(:empty) { color: #b91c1c; font-size: 0.875rem; }
</style>
<script>
const form = document.querySelector("#signup");
const summary = document.querySelector("#error-summary");

function validate(data) {
  const errors = {};
  if (!data.get("email") || !data.get("email").includes("@"))
    errors.email = "Enter a valid email address.";
  if (!data.get("password") || data.get("password").length < 8)
    errors.password = "Password must be at least 8 characters.";
  return errors;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const errors = validate(new FormData(form));
  for (const field of ["email", "password"]) {
    const input = form.elements[field];
    input.setAttribute("aria-invalid", String(Boolean(errors[field])));
    document.querySelector(`#${field}-error`).textContent = errors[field] || "";
  }
  if (Object.keys(errors).length) {
    summary.textContent = "Fix the highlighted fields before signing up.";
    summary.focus();
    return;
  }
  try {
    const res = await fetch("/signup", { method: "POST", body: new FormData(form) });
    if (!res.ok) throw new Error("Submit failed");
    summary.textContent = "";
  } catch {
    summary.textContent = "Signup could not be submitted. Try again.";
    summary.focus();
  }
});
</script>
```

## What Changed and Why

- Added `novalidate` so custom validation controls the error path consistently.
- Added a focusable error summary with `role="alert"` so the failure is announced.
- Added field-level error elements and `aria-describedby` so each message has a programmatic target.
- Replaced `form.reset()` with value-preserving validation so users do not lose valid input.
- Set `aria-invalid` per field so state is not communicated by copy alone.
- Added a minimal `validate()` function and error styles so the example is self-contained and runnable.
- Added submit failure handling so a missing backend does not clear the form or break the example.
