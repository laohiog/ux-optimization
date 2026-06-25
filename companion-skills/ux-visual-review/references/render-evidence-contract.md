# Render Evidence Contract

Use UTF-8 JSON with these root fields:

`schema_version`, `product_type`, `user_task`, `protected_evidence`, `requirements`, `states`.

Product type is one of `operational_tool`, `editor_workspace`, `data_product`, or `brand_surface`.

`requirements` contains:

- `high_risk`
- `runtime_kind`: `native` or `web`
- `default_size` and `minimum_size` with positive `width` and `height`
- `required_cases`: explicit combinations of `state_id`, `size_kind`, and `scale_percent`

High-risk products require `default`, `loading`, `error`, and `disabled`. Native desktop default state must cover default and minimum sizes at 100%, 125%, and 150%. Web default state must cover default and minimum sizes at 100% plus 125% zoom.

Each state contains:

- `id`, `size_kind`, `scale_percent`
- `evidence_label`: `RUNTIME_PASS`, `STATIC_ONLY`, `UNVERIFIED`, or `BLOCKED`
- `source`: `native_runtime`, `browser_runtime`, `screenshot_only`, or `static_only`
- `viewport`: width and height
- `content`: width and height
- `expected_scroll`: horizontal and vertical booleans
- `regions`

Each key region contains:

- `id` and `role`
- `bounds` and optional `text_bounds`
- `edge_policy`: `inset` or `docked`
- `edge_policy_reason`
- `line_height`
- `fully_visible`, `text_clipped`, and `overlaps`

For `inset`, every edge margin must be at least `max(8px, 0.35 × line_height)`. For `docked`, the complete region must remain inside the viewport and actually touch an edge within 1px; otherwise it is not docked.

Required roles are `primary_action` and `status_feedback`; high-risk products also require `destructive_action`.
