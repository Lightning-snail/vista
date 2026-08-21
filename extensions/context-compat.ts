// vista · context-compat
// Small helpers shared across runtimes to read the live conversation and to
// tell whether a marker message (e.g. "vista injected") is the newest of its
// kind — so the extension does not re-inject after a disable or a compaction.

export type CtxMessage = {
  type?: string;
  customType?: string;
  content?: string;
  [k: string]: unknown;
};

/** Flatten the session branch into the list of messages the model actually sees. */
export function contextMessages(
  sessionManager: {
    getBranch?(): unknown[];
    [k: string]: unknown;
  },
): CtxMessage[] {
  let branch: unknown[] = [];
  try {
    branch = sessionManager.getBranch?.() ?? [];
  } catch {
    return [];
  }
  return branch.filter(
    (e): e is CtxMessage => typeof e === "object" && e !== null,
  );
}

/**
 * Whether the newest of the given marker types is the *active* type.
 * Compaction drops summarized entries, so once the active marker is gone the
 * caller knows to inject again.
 */
export function latestMarkerIsActive(
  messages: CtxMessage[],
  activeType: string,
  disabledType: string,
): boolean {
  let last: string | undefined;
  for (const m of messages) {
    const t = m.customType ?? m.type;
    if (t === activeType || t === disabledType) last = t;
  }
  return last === activeType;
}