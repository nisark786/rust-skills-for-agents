"""Focused regression rules for reviewed decisions, not a general prose verifier."""
import hashlib
import json
import re

# Per skill: trigger cue, required advice, contradictory instruction.
# The third field is deliberately an example of BAD advice used by mutation tests.
POLICY = {
    "actix": ("worker", "outside the server factory", "Create shared state separately inside each worker"),
    "api-design": ("variant", "can itself break clients", "Adding non_exhaustive is always compatible"),
    "architecture": ("crate", "start with modules", "Create a separate service for every module"),
    "async": ("pending", "wake the latest waker", "Keep only the first waker"),
    "auth": ("tenant", "deny by default", "Trust the client-supplied tenant header"),
    "axum": ("axum", "single body consumer last", "Place Json before State"),
    "backend": ("retry", "fingerprint validated inputs", "Retry every mutation automatically"),
    "cargo": ("feature", "never delete the lockfile", "Delete Cargo.lock to fix resolution"),
    "cli": ("cli", "diagnostics on stderr", "Print diagnostics to stdout in JSON mode"),
    "code-review": ("line-specific", "separate pre-existing issues", "Invent findings to fill a quota"),
    "collections": ("order", "avoid relying on hash iteration order", "Rely on HashMap iteration order"),
    "concurrency": ("deadlock", "lock order", "Acquire locks in arbitrary order"),
    "core": ("missing", "do not turn malformed data into defaults", "Treat malformed input as missing"),
    "database": ("postgresql", "same transaction connection", "Retry only the last statement on serialization failure"),
    "debugging": ("linker", "vary one factor at a time", "Delete all caches before reproducing"),
    "desktop": ("tauri", "authorize commands in Rust", "Trust frontend validation alone"),
    "devops": ("container", "restrict workflow permissions", "Grant write-all to pull requests"),
    "documentation": ("rustdoc", "use hidden setup sparingly", "Assume cargo doc executes examples"),
    "embedded": ("interrupt", "volatile accesses alone do not synchronize", "Volatile guarantees synchronization"),
    "error-handling": ("error", "preserve Error::source", "Discard all errors with .ok()"),
    "ffi": ("buffer", "quiesce callbacks before freeing context", "Free context while callbacks are active"),
    "grpc": ("tonic", "preserve field numbers", "Reuse removed protobuf field numbers"),
    "macros": ("derive", "preserve generics", "Evaluate every argument twice"),
    "messaging": ("duplicate", "acknowledge consumption after durable success", "Acknowledge messages before commit"),
    "networking": ("tcp", "preserve surplus bytes", "Assume each read is a complete frame"),
    "observability": ("tracing", "skip sensitive arguments by default", "Log bearer tokens for debugging"),
    "ownership": ("cloning", "clone only when independent ownership", "Clone every value even if a reference is sufficient"),
    "parallelism": ("rayon", "associative merge", "Assume every reduction is deterministic"),
    "patterns": ("state", "keep fields private", "Expose unchecked constructors for convenience"),
    "performance": ("latency", "reproducible baseline", "Claim speedups from a single debug run"),
    "redis": ("redis", "atomic compare-and-delete", "Release a lease with a bare DEL"),
    "refactoring": ("order", "characterization case", "Rewrite expected results to match changed behavior"),
    "security": ("rustsec", "inspect cargo.lock", "Dismiss all transitive advisories"),
    "testing": ("flaky", "avoid arbitrary sleeps", "Use arbitrary sleeps for synchronization"),
    "tokio": ("tokio", "dropping a JoinHandle detaches", "Dropping a JoinHandle cancels the task"),
    "type-system": ("dyn", "check dyn compatibility", "Every trait supports dyn dispatch"),
    "unsafe": ("soundness", "seek a safe standard library alternative", "Add unsafe impl Send to silence the compiler"),
    "wasm": ("wasm", "avoid retaining raw linear-memory views", "Keep raw views across memory growth"),
}


def normalized(text):
    return " ".join(text.casefold().replace("`", "").split())


def fingerprint(body, example):
    """Identify the reviewed instructions and example, independent of checkout EOLs."""
    parts = [s.replace("\r\n", "\n") for s in (body, example)]
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False).encode("utf-8")).hexdigest()


def check_revision(name, body, example, reviewed):
    actual = fingerprint(body, example)
    if reviewed.get(name) != actual:
        raise ValueError(
            f"{name}: guidance changed. Review the instructions and example before "
            f"updating evaluations/reviewed.json. Current fingerprint: {actual}"
        )


# Detect unconditional cloning even with Markdown, passive voice or a lead-in.
CLONE = r"(?:clon(?:e|es|ed|ing)|duplicat(?:e|es|ed|ing))"
BLANKET = re.compile(
    rf"\b(?:always|automatically|unconditionally|by default)\s*,?\s*(?:call |use )?\.?{CLONE}\b"
    rf"|\b{CLONE}\s+(?:all|each|every)\s+(?:borrowed )?(?:values?|inputs?|references?|arguments?)\b"
    rf"|\b{CLONE}\s+(?:as (?:the |a )?first (?:resort|response|step)|automatically|by default)\b"
)
CAUTION = re.compile(r"\b(?:never|avoid|not|don't|shouldn't|mustn't|cannot|instead of|only when)\b")


def advises_blanket_cloning(text):
    plain = normalized(text).replace("’", "'").replace("*", "")
    for clause in re.split(r"[!?;]|\.(?=\s|$)|\b(?:but|however)\b", plain):
        if BLANKET.search(clause) and not CAUTION.search(clause):
            return True
    return False


def check_guidance(case, body, example):
    name = case["skill"]
    cue, required, forbidden = POLICY[name.removeprefix("rust-")]
    if cue not in normalized(case["trigger"]) or cue in normalized(case["skip"]):
        raise ValueError(f"{name}: check positive/negative scenario for {cue!r}")
    if normalized(case["check"]) not in normalized(body.partition("## Verification")[2]):
        raise ValueError(f"{name}: evaluation rubric drifted from verification instructions")
    instructions = normalized(body.partition("## Verification")[0])
    if normalized(required) not in instructions:
        raise ValueError(f"{name}: missing reviewed rule {required!r}")
    if name == "rust-ownership" and any(advises_blanket_cloning(t) for t in (body, example)):
        raise ValueError(f"{name}: contradictory advice to clone by default")
    # Match a standalone directive without treating "do not ..." as an instruction to do it.
    for line in (body + "\n" + example).splitlines():
        for sentence in re.split(r"(?<=[.!?])\s+", normalized(line)):
            if sentence.lstrip("-* ").startswith(normalized(forbidden)):
                raise ValueError(f"{name}: contradictory instruction {forbidden!r}")
