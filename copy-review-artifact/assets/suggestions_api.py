"""Helpers for writing a review config. Import with: from suggestions_api import occ, make_adder."""

def occ(old, new=None, pre="", kind="inline", stack=False):
    """One place in the page. old is the exact HTML to replace, new the replacement (None deletes).
    pre is unchanged HTML just before old, used to make the match unique.
    kind is 'inline' (inside a line of text) or 'block' (a whole element). stack puts old above new."""
    return dict(pre=pre, old=old, new=new, kind=kind, stack=stack)

def make_adder(store):
    def add(id, tag, where, reason, occs, prev_old=None, prev_new=None, mode="replace"):
        """tag is one of: Eyebrow (locked, cannot be rejected), Headline, Fragment, Clarity, Accuracy,
        Naming, SEO, GEO, Rhythm, Label. mode is replace, delete or insert."""
        store.append(dict(id=id, tag=tag, where=where, reason=reason, occs=occs,
                          prev_old=prev_old, prev_new=prev_new, mode=mode))
    return add
