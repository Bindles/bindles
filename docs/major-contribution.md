# Typed context iteration for `anyhow`

**Status:** design + roadmap (not implemented)
**Upstream request:** [dtolnay/anyhow#434](https://github.com/dtolnay/anyhow/issues/434)
**Target:** additive `anyhow` 1.x release

## Problem

`anyhow::Error::chain()` yields every layer as `&(dyn Error + 'static)`. Layers added with
`.context(value)` are stored in a private `ContextError<C, E>` wrapper, so `chain()` hands the
caller a trait object whose concrete wrapper type cannot be named or downcast.

Only the outermost layer is reachable through `Error::downcast_ref::<C>()`. A context value that
does not implement `Error` — a `Tag` enum, a request id, an HTTP status — becomes unreachable once
another context is added on top of it:

```rust
use std::fmt;

#[derive(Debug, Clone, Copy)]
enum Tag { One, Two }

impl fmt::Display for Tag {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt::Debug::fmt(self, f)
    }
}

fn bails() -> anyhow::Result<()> {
    anyhow::bail!("bad")
}

fn add_two_tags() -> anyhow::Result<()> {
    bails().context(Tag::One)?;   // Tag is not an Error
    Ok(())
}

let err = add_two_tags().context(Tag::Two).unwrap_err();
assert!(err.downcast_ref::<Tag>().is_some()); // only Tag::Two

for layer in err.chain() {
    // no way to ask this layer for its Tag
}
```

## Goals

- Iterate every value attached to an existing error by `.context` / `.with_context`,
  outermost first.
- Type-erased downcast (`downcast_ref::<T>()`, `is::<T>()`) without requiring `T: Error`.
- Keep each layer's `Display` available for logging.
- O(depth) traversal, no allocation, no per-error size increase.
- No change to `chain()`, `downcast_ref()`, backtrace capture, or `no_std` support.

## Non-goals

- Mutable access to contexts, or removing/reordering layers.
- Making `ContextError` public.
- Recovering contexts hidden behind an erased `Box<dyn Error>` boundary.
- Changing the existing `chain()` iterator.

## Proposed API

```rust
impl Error {
    /// Iterates the values added by `context` and `with_context`,
    /// outermost first.
    pub fn context_chain(&self) -> ContextChain<'_>;
}

pub struct ContextChain<'a> { /* private */ }

impl<'a> Iterator for ContextChain<'a> {
    type Item = ContextLayer<'a>;
}

pub struct ContextLayer<'a> { /* private */ }

impl<'a> ContextLayer<'a> {
    pub fn downcast_ref<T: 'static>(&self) -> Option<&'a T>;
    pub fn is<T: 'static>(&self) -> bool;
    pub fn type_id(&self) -> TypeId;
}

impl fmt::Display for ContextLayer<'_> { /* forwards to the context value */ }
```

Example:

```rust
#[derive(Debug)]
enum Tag { Upload, Retry }

let tags: Vec<&Tag> = err
    .context_chain()
    .filter_map(|layer| layer.downcast_ref::<Tag>())
    .collect();
assert_eq!(tags.len(), 2);
```

### Semantics

- One item per `.context`/`.with_context` call on a `Result` or `Error`. `Option::context`
  creates a root `DisplayError`, not a context layer, so it is not yielded.
- `anyhow!` / `bail!` messages are not contexts; `chain()` remains the way to see them.
- The same type used twice produces two items.
- A traversal stops at a type-erased boundary such as `Error::from_boxed` or a foreign
  `source()`; contexts beyond that boundary are not visible.
- `Display` of a layer matches what `chain()` prints for that wrapper today.

## Implementation sketch

`ErrorImpl<E>` already carries a static `ErrorVTable` with `object_downcast`, used by
`Error::downcast_ref`. Contexts are stored as `ContextError<C, E>` with the context in `C` and
the source in `E`. The change is confined to the private vtable and a new iterator.

Add three entries to `ErrorVTable`:

```rust
struct ErrorVTable {
    // ... existing entries ...
    // Safety: requires the layout described by the installer.
    context_ref: unsafe fn(Ref<ErrorImpl>) -> Option<(Ref<()>, TypeId)>,
    context_display: unsafe fn(Ref<ErrorImpl>, &mut fmt::Formatter<'_>) -> fmt::Result,
    next_context: unsafe fn(Ref<ErrorImpl>) -> Option<Ref<ErrorImpl>>,
}
```

- `ContextError<C, E>` installs functions that return a type-erased `Ref<'a, ()>` to `C` plus
  `TypeId::of::<C>()`, format that same `C`, and advance to the next layer.
- Every other constructor installs functions returning `None`, so the iterator ends at a
  non-context layer.
- Lifetimes are late-bound: every `Ref` in these signatures borrows from the input
  `Ref<ErrorImpl>`, exactly like the existing `object_downcast` entry. The vtable never returns
  a `'static` reference into an `Error`, and the functions stay `unsafe` because they operate on
  erased layouts. This mirrors `object_downcast` and `context_downcast`.
- `next_context` is the only subtle case: when `E = Error` the next layer is the inner
  `ErrorImpl` pointer held by that `Error`. For a foreign `E` there is no further layer.
  A `TypeId::of::<E>() == TypeId::of::<Error>()` branch inside the monomorphized function
  handles this without exposing `ContextError`.
- `ContextChain` holds `&'a Error` plus the current `Ref<'a, ErrorImpl>`. `ContextLayer` stores
  the `Ref<'a, ()>`, its `TypeId`, and the `Ref<'a, ErrorImpl>` needed for `Display`.
  `downcast_ref` checks the `TypeId` and casts the pointer; `Display` invokes the formatting
  entry. No fat pointer or trait upcasting is required.
- No allocation, no `Vec`, no changes to `Error`'s layout.

`no_std` compatibility is preserved: `core::any::TypeId`, `core::fmt::Display`, and function
pointers are all available without `std`.

## Why not simpler alternatives

| Alternative | Why rejected |
| --- | --- |
| Change `chain()` to yield `&dyn Any` | Breaking change for every `chain()` caller. |
| Store contexts in a `Vec<Box<dyn Any>>` | Adds allocation and bytes to every `Error`. |
| Add only `contexts::<T>() -> impl Iterator<Item = &T>` | Still needs the same vtable hook, and callers cannot inspect several types or print the layer. |
| Make `ContextError` public | Leaks an implementation detail and creates a large public API surface. |
| Require `T: Error` | Excludes the motivating tag/metadata use case. |

## Testing plan

- `tests/test_context.rs`: the `Tag` example from #434; three nested contexts; repeated types;
  `with_context`; `Option::context`; a foreign root error; a type-erased boundary.
- Assert order, `Display` output, `downcast_ref` success and failure, `is`, and `type_id`.
- Build the `no_std` configuration (`--no-default-features`) and the existing feature matrix.
- Run `cargo miri test` over the new pointer paths, and the existing nightly
  `-Zrandomize-layout` job. Add a dedicated 32-bit or big-endian CI job as part of the
  hardening milestone; anyhow's current workflow does not have one.
- Measure binary-size impact of the added vtable entries with `cargo bloat` before and after;
  the expected change is a few pointers per monomorphized error type, not per value.

## Roadmap

1. **Agreement (week 1):** post this design on #434 and supersede the earlier `chainable`
   proposal; confirm the name and whether `ContextLayer` should expose `source()`.
2. **Prototype (week 1–2):** vtable hooks and `ContextChain` behind the internal module;
   land the `Tag` test first.
3. **Hardening (week 2–3):** nested `Error`, type-erased boundaries, no_std, miri, docs and
   changelog. No public API changes outside the two new items.
4. **Release (week 3–4):** ship in a 1.x minor. Optional follow-ups: `Error::contexts::<T>()`
   convenience filter, and `ContextLayer::source()` for mixed iteration.

## Risks

- **Unsafe pointer traversal.** `next_context` follows the inner `Error` pointer. It must be
  covered by miri and by tests that nest contexts around every constructor.
- **Type-erased boundaries.** Contexts beneath `Error::from_boxed` or a foreign `source()` are
  intentionally invisible; this must be documented rather than guessed at.
- **API naming.** `ContextLayer` must not collide with the `Context` trait in docs or imports.
- **Size budget.** Vtable entries are static, but monomorphization count can grow; measure
  before release.
