#!/usr/bin/env python3
"""Check every damage manifest against the format and the oracle.

The harness that applies the manifests lives in zvolrescue
(`tests/golden/run-matrix.py`); a manifest it cannot place is reported
`n/a` there, and one with a key misspelt is a key left out, which is
worse: what stands for it is a default. This says so before a run does,
on every push here:

  * the file parses, and its `id` is its name;
  * every key is one the format has, at every level;
  * patterns, ranges and structure targets are in the format's grammar;
  * every member, top-level vdev, dataset and volume a manifest names is
    in an oracle of what it is written against: its `image` names a pool,
    by the name that pool's `layout.json` gives (`golden` where it names
    none), and then any image of that pool will do — on the others the
    case is n/a — or one image by its tag (`golden-v2`); a satellite's
    manifests (`sat-<name>`) are here before its oracle is, the build
    being judged by them, and until it comes they are held to the format
    alone;
  * an older copy is `round6` (the copies the image's release holds) and
    named only for a member the release holds one of;
  * expected outcomes, of the volumes, of the files (`expect.files`,
    only where the oracle has a files.json) and of the history
    (`expect.timeline`, only where it has zpool-history-il.txt), are the
    format's, and never
    `defect`, for kinds of
    group ZFS has (a manifest may expect for a kind the published image
    lacks: it is also run on pools `ztest` builds);
  * the count `manifests/README.md` gives is the number of manifests.

Usage: tools/lint-manifests.py [ROOT]   (ROOT: this repository, default .)
Exit 0 when every manifest passes, 1 otherwise, with every finding listed.
"""

import json
import os
import re
import sys
import tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import redundancy  # noqa: E402

CLASSES = {"labels", "partition", "metadata", "data", "member", "older-self", "control"}
OUTCOMES = {"recovered", "bit-exact", "reconstructed", "refused"}
TOP_KEYS = {"id", "description", "classes", "damage", "expect", "held_out", "recovery", "image"}
DAMAGE_KEYS = {"member", "target", "pattern", "range"}
TARGET_KEYS = {"object", "block", "copy", "pieces", "level"}
EXPECT_KEYS = {"outcome", "volumes", "by_group_kind", "evidence", "files", "timeline"}
RECOVERY_KEYS = {"assume_members", "hints", "order", "search_order", "roots", "key"}
MEMBER_KEYS = {"leaf", "top", "kind"}
SHAPES = {"objset", "dnode-block", "data", "indirect", "crypto-key"}
LABEL_PARTS = {"", "whole", "vdev_phys", "rings", "uberblocks"}
SIZE = re.compile(r"-?\d+\s*([KMG]i?B?)?")
PERCENT = re.compile(r"\d+(\.\d+)?%")
RING_SLOTS = 32
# The kinds of group a manifest may give an expectation for. A manifest
# is run against the published image and against the pools the harness
# builds with `ztest` on the spot, so it may name a kind the published
# image does not have.
GROUP_KINDS = {"mirror", "raidz1", "raidz2", "raidz3", "draid1", "draid2", "draid3"}


class Image:
    """What the oracle of one image says a manifest may name."""

    def __init__(self, oracle):
        self.dir = oracle
        layout = json.load(open(os.path.join(oracle, "layout.json")))
        # The class of a special or dedup vdev, which `zdb -C` (and a
        # layout made from it) does not give, from `zpool status`.
        status = os.path.join(oracle, "zpool-status.txt")
        if os.path.exists(status):
            bias = redundancy.biases(open(status, errors="replace").read())
            for top in layout.get("tops", []):
                if top["index"] in bias and not top.get("alloc_bias") and not top.get("log"):
                    top["alloc_bias"] = bias[top["index"]]
        self.layout = layout
        self.tag = layout.get("image_tag", "")
        self.members = layout["members"]
        self.kinds = {m["group_kind"] for m in self.members.values()}
        self.tops = {m["top"] for m in self.members.values()}
        self.pool = pool = layout["pool"]
        # Without a `zfs list` capture (a pool `ztest` built) the names
        # of its datasets are not known here, and are not checked.
        self.datasets = None
        listed = os.path.join(oracle, "zfs-list.txt")
        if os.path.exists(listed):
            names = [line.split("\t")[0] for line in open(listed)]
            self.datasets = {n[len(pool) + 1:] for n in names if "@" not in n and n != pool}
        self.volumes = set()
        hashed = os.path.join(oracle, "volumes.sha256")
        if os.path.exists(hashed):
            for line in open(hashed):
                name = line.split()[1].split("@")[0]
                self.volumes |= {name, name[len(pool) + 1:]}
        # `expect.files` is judged against what the kernel read out of the
        # pool's filesystems.
        self.files = os.path.exists(os.path.join(oracle, "files.json"))
        # `expect.timeline`, against the pool's own record of its history.
        self.history = os.path.exists(os.path.join(oracle, "zpool-history-il.txt"))
        # `range = "slack"` is placed from the metaslabs this capture gives.
        self.zdb_c = os.path.exists(os.path.join(oracle, "zdb-C.txt"))
        self.older = set()
        release = os.path.join(oracle, "SHA256SUMS-release.txt")
        if os.path.exists(release):
            for line in open(release):
                f = line.split()[1]
                if f.startswith("round6-"):
                    self.older.add(f[len("round6-"):-len(".zst")])

    def blocks_of(self, dataset):
        """The top-level vdevs each block of a dataset has a copy on
        (redundancy.block_tops), from the oracle's `zdb -dddddd` of it;
        `mos` is the pool's own metadata. Empty where the oracle has no
        such capture."""
        if not hasattr(self, "_blocks"):
            self._blocks, self._captures = {}, None
        if dataset in self._blocks:
            return self._blocks[dataset]
        if self._captures is None:
            self._captures = {}
            d = os.path.join(self.dir, "zdb-dddddd")
            for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
                path = os.path.join(d, name)
                with open(path, errors="replace") as f:
                    m = re.match(r"Dataset (\S+) \[", f.readline())
                if m:
                    self._captures[m.group(1)] = path
        path = self._captures.get(dataset if dataset == "mos" else f"{self.pool}/{dataset}")
        blocks = redundancy.block_tops(open(path, errors="replace").read()) if path else []
        self._blocks[dataset] = blocks
        return blocks

    def member(self, spec):
        """The member a reference names, as the harness resolves it, or
        None. A string is a member's role or `<kind>-<i>[a-d]`; a table
        is {kind, leaf, top}, with the widest top-level vdev when it
        gives neither kind nor top."""
        if isinstance(spec, str):
            if spec in self.members:
                return spec
            m = re.fullmatch(r"([a-z0-9]+)-(\d+)([a-d])?", spec)
            if not m:
                return None
            leaf = int(m.group(2)) if not m.group(3) else "abcd".index(m.group(3))
            return self.member({"kind": m.group(1), "leaf": leaf})
        kind, leaf, top = spec.get("kind"), spec.get("leaf", 0), spec.get("top")
        if top is None and not kind:
            counts = {}
            for info in self.members.values():
                counts[info["top"]] = counts.get(info["top"], 0) + 1
            top = min(counts, key=lambda t: (-counts[t], t))
        for role, info in self.members.items():
            if kind and info["group_kind"] != kind:
                continue
            if top is not None and info["top"] != top:
                continue
            if info["index"] == leaf:
                return role
        return None


UNBUILT_SAID = set()


class Everything:
    """A set that holds anything."""

    def __contains__(self, item):
        return True


class Unbuilt:
    """A satellite whose oracle is not here yet: what is built is judged
    by its manifests, which are here first, so they are held to the
    format alone until the oracle comes — no member, top-level vdev,
    dataset or volume they name is checked, and a satellite has no older
    copies."""

    def __init__(self, pool):
        self.dir, self.pool, self.tag = pool, pool, ""
        self.members = {"?": {"file": "?", "group_kind": "?", "top": 0, "index": 0}}
        self.kinds = self.tops = self.volumes = Everything()
        self.datasets = None
        self.files = self.history = self.zdb_c = True
        self.older = set()

    def member(self, spec):
        return "?"


def check_range(spec):
    """None, or what is wrong with a `range`."""
    if not isinstance(spec, str):
        return "a range is a string"
    if spec == "slack":
        return None
    if spec.startswith("label:"):
        which, _, part = spec[len("label:"):].partition("/")
        if which not in ("all", ""):
            for name in which.split(","):
                if name.strip() not in ("L0", "L1", "L2", "L3"):
                    return f"label {name!r} is none of L0..L3"
        if part not in LABEL_PARTS:
            return f"label part {part!r} is none of {sorted(LABEL_PARTS - {''})}"
        return None
    for prefix in ("data:", "span:"):
        if spec.startswith(prefix):
            a, sep, b = spec[len(prefix):].partition("..")
            if not sep or not PERCENT.fullmatch(a) or (b and not PERCENT.fullmatch(b)):
                return f"{prefix} takes N%..M% or N%.."
            return None
    a, sep, b = spec.partition("..")
    if not sep:
        return "a byte range is start..end"
    for side in (a, b):
        if side and not SIZE.fullmatch(side.strip()):
            return f"{side!r} is not a size (N, with K/M/G, KiB/MiB/GiB)"
    return None


def check_pattern(pattern, image, role, rng):
    """Findings about one damage's pattern."""
    out = []
    name, _, arg = pattern.partition(":")
    if name in ("zeros", "random", "truncate", "missing", "unreadable") and not arg:
        if name == "missing" and rng is not None:
            out.append("`missing` takes no range: the member is not given at all")
    elif name in ("flip-bits", "shift") and arg.isdigit() and int(arg) > 0:
        pass
    elif name == "grow" and arg and SIZE.fullmatch(arg):
        pass
    elif name == "older-self" and arg:
        if arg != "round6" and not (image.tag and arg == f"{image.tag}-round6"):
            out.append(f"older-self source {arg!r} is not `round6`, the copies this image's release holds")
        if role and image.members[role]["file"] not in image.older:
            out.append(f"no older copy of {image.members[role]['file']} in the release")
    elif name == "forged-txg" and arg.isdigit() and int(arg) > 0:
        if int(arg) % RING_SLOTS == 0:
            out.append(f"forged-txg:{arg} lands on the slot it came from")
        if not (isinstance(rng, str) and rng.startswith("label:")
                and rng.endswith(("/rings", "/uberblocks"))):
            out.append("forged-txg needs a `label:…/rings` range")
    else:
        out.append(f"pattern {pattern!r} is not in the format")
    return out


def check_target(target, image):
    out = []
    if not isinstance(target, dict):
        return ["a target is a table"]
    out += [f"target key {k!r} is not in the format" for k in target if k not in TARGET_KEYS]
    obj = target.get("object")
    if not isinstance(obj, str) or ":" not in obj:
        return out + ["a target names `object = \"<dataset>:<shape>\"`"]
    dataset, _, shape = obj.rpartition(":")
    if shape not in SHAPES:
        out.append(f"shape {shape!r} is none of {sorted(SHAPES)}")
    if dataset == "mos":
        if shape != "objset":
            out.append("of the MOS only `mos:objset` is a target")
    elif dataset != "any" and image.datasets is not None and dataset not in image.datasets:
        out.append(f"no dataset {dataset!r} in the oracle")
    elif (shape in ("data", "indirect") and dataset != "any" and image.datasets is not None
          and dataset not in image.volumes):
        out.append(f"{dataset!r} is not a volume: `{shape}` is a volume's")
    block = target.get("block")
    if block is not None and not (
        (isinstance(block, int) and not isinstance(block, bool) and block >= 0)
        or block == "all"
        or (isinstance(block, str) and block.startswith("on:") and block[3:] in image.kinds)
    ):
        out.append(f"block {block!r} is an index, `all` or on:<kind> of {sorted(image.kinds)}")
    copy = target.get("copy")
    if copy is not None and not (copy == "all" or (isinstance(copy, int) and 0 <= copy <= 2)):
        out.append(f"copy {copy!r} is 0, 1, 2 or `all`")
    if target.get("pieces", "all") not in ("all", "one"):
        out.append(f"pieces {target['pieces']!r} is `all` or `one`")
    level = target.get("level")
    if level is not None and not (isinstance(level, int) and level >= 0):
        out.append(f"level {level!r} is a level of the block tree, 0 and up")
    return out


def check_member_spec(spec, image):
    out = []
    if isinstance(spec, dict):
        out += [f"member key {k!r} is not in the format" for k in spec if k not in MEMBER_KEYS]
        if "top" in spec and spec["top"] not in image.tops:
            out.append(f"top-level vdev {spec['top']} is not in the image ({sorted(image.tops)})")
    elif not isinstance(spec, str):
        return ["a member is a name or {leaf, top, kind}"]
    role = image.member(spec)
    if role is None:
        out.append(f"no member {spec} in the image")
    return out, role


def check_outcome(value, where):
    values = [value] if isinstance(value, str) else value
    if not isinstance(values, list) or not values:
        return [f"{where} is an outcome or a list of them"]
    out = []
    for v in values:
        if v == "defect":
            out.append(f"{where}: `defect` is what a run outside its category is, never what one expects")
        elif v not in OUTCOMES:
            out.append(f"{where}: {v!r} is none of {sorted(OUTCOMES)}")
    return out


def check_redundancy(m, image):
    """`expect.outcome`, as the harness picks it for this image (its
    `by_group_kind` for the kinds the damage reaches), against what the
    redundancy arithmetic leaves the case (redundancy.py), where that
    decides."""
    layout = getattr(image, "layout", None)
    expect = m.get("expect")
    if not layout or not isinstance(expect, dict) or "outcome" not in expect:
        return []
    tops, case = redundancy.assess(m, layout, image.member)
    want = redundancy.implied(case, m)
    if want is None:
        return []
    # Past a vdev's redundancy, and the volumes the case names are kept
    # elsewhere too, block by block, with the pool's own metadata: they
    # come back whole (redundancy.py, "A block is kept in more places").
    named = expect.get("volumes")
    if want == "refused" and isinstance(named, list) and named and hasattr(image, "blocks_of"):
        past = {t for t, v in tops.items() if v["position"] == "past" and v["holds_data"]}
        short = lambda v: v[len(image.pool) + 1:] if v.startswith(image.pool + "/") else v
        if all(redundancy.kept_elsewhere(image.blocks_of(d), past) for d in ["mos"] + [short(v) for v in named]):
            want = "recovered"
    kinds = {image.members[r]["group_kind"] for d in m.get("damage", []) if "member" in d
             for r in [image.member(d["member"])] if r}
    outcome = expect["outcome"]
    for kind, alt in expect.get("by_group_kind", {}).items():
        if kind in kinds:
            outcome = alt
            break
    accepted = [outcome] if isinstance(outcome, str) else list(outcome)
    problem = redundancy.contradiction(want, accepted)
    if not problem:
        return []
    at = ", ".join(f"top {t} ({v['kind']}): {v['lost']} lost of {v['parity']} to spare" for t, v in tops.items())
    return [f"expect.outcome: {problem} ({at})"]


def lint(path, images):
    """Every finding about one manifest file. A manifest is held to every
    oracle of the pool or the image its `image` names, and passes when
    one of them has all it names: on the others it is n/a when it runs,
    as a case aimed at what only one image of a pool holds is."""
    stem = os.path.basename(path)[: -len(".toml")]
    try:
        m = tomllib.load(open(path, "rb"))
    except tomllib.TOMLDecodeError as e:
        return [f"does not parse: {e}"]
    name = m.get("image", "golden")
    if isinstance(name, str) and name not in images and name.startswith("sat-"):
        if name not in UNBUILT_SAID:
            UNBUILT_SAID.add(name)
            print(f"{name}: no oracle here yet, its manifests held to the format alone", file=sys.stderr)
        return lint_against(m, stem, Unbuilt(name))
    if not isinstance(name, str) or name not in images:
        return [f"key {k!r} is not in the format" for k in m if k not in TOP_KEYS] + \
            [f"image {name!r} names no pool or image an oracle here describes ({sorted(images)})"]
    found = [(lint_against(m, stem, image), image) for image in images[name]]
    if any(not f for f, _ in found):
        return []
    best, image = min(found, key=lambda x: len(x[0]))
    where = f" (against {os.path.basename(image.dir)})" if len(found) > 1 else ""
    return [e + where for e in best]


def lint_against(m, stem, image):
    """Every finding about one manifest, held to one image's oracle."""
    out = [f"key {k!r} is not in the format" for k in m if k not in TOP_KEYS]
    if m.get("id") != stem:
        out.append(f"id {m.get('id')!r} is not the file's name {stem!r}")
    if not stem.startswith(tuple(f"{c}-" for c in CLASSES | {"combo"})):
        out.append("a manifest is named <class>-<variant> or combo-<variant>")
    if not isinstance(m.get("description"), str) or not m["description"].strip():
        out.append("no description")
    classes = m.get("classes")
    if not isinstance(classes, list) or not classes:
        out.append("no classes")
    else:
        out += [f"class {c!r} is none of {sorted(CLASSES)}" for c in classes if c not in CLASSES]
    if "held_out" in m and not isinstance(m["held_out"], bool):
        out.append("held_out is true or false")

    damage = m.get("damage", [])
    if not isinstance(damage, list):
        out.append("[[damage]] is a list of tables")
        damage = []
    elif not damage and not m.get("recovery") and m.get("classes") != ["control"]:
        out.append("no [[damage]], and no [recovery]: a case damages something or tells the tool "
                   "something, or is the control (classes = [\"control\"])")
    for i, d in enumerate(damage, 1):
        at = f"damage {i}"
        out += [f"{at}: key {k!r} is not in the format" for k in d if k not in DAMAGE_KEYS]
        if ("member" in d) == ("target" in d):
            out.append(f"{at}: names a member or a target, one of the two")
            continue
        pattern = d.get("pattern")
        if not isinstance(pattern, str):
            out.append(f"{at}: no pattern")
            continue
        role = None
        if "target" in d:
            if "range" in d:
                out.append(f"{at}: a target is placed by the oracle, not by a range")
            out += [f"{at}: {e}" for e in check_target(d["target"], image)]
            if pattern not in ("zeros", "random") and not pattern.startswith("flip-bits:"):
                # `unreadable` too is a range on a member: the map it is
                # written into is a member's.
                out.append(f"{at}: a target is overwritten (zeros, random, flip-bits), not {pattern!r}")
        else:
            if d["member"] == "every":
                # The same place on every member of the pool: a range,
                # which a member absent or moved does not have.
                if "range" not in d or not pattern.startswith(("zeros", "random", "flip-bits:", "unreadable")):
                    out.append(f"{at}: `every` member is overwritten over a range (zeros, random, flip-bits, "
                               f"unreadable), the same on each")
            else:
                found, role = check_member_spec(d["member"], image)
                out += [f"{at}: {e}" for e in found]
            if "range" in d:
                problem = check_range(d["range"])
                if problem:
                    out.append(f"{at}: {problem}")
                elif d["range"] == "slack" and not image.zdb_c:
                    out.append(f"{at}: `slack` is placed from the oracle's zdb -C capture, which {image.pool}'s oracle lacks")
        out += [f"{at}: {e}" for e in check_pattern(pattern, image, role, d.get("range"))]

    expect = m.get("expect")
    if not isinstance(expect, dict):
        out.append("no [expect]")
    else:
        out += [f"expect: key {k!r} is not in the format" for k in expect if k not in EXPECT_KEYS]
        if "outcome" not in expect:
            out.append("expect: no outcome")
        else:
            out += check_outcome(expect["outcome"], "expect.outcome")
        if "files" in expect:
            out += check_outcome(expect["files"], "expect.files")
            if not image.files:
                out.append(f"expect.files: {image.pool}'s oracle has no files.json to judge them by")
        if "timeline" in expect:
            out += check_outcome(expect["timeline"], "expect.timeline")
            if not image.history:
                out.append(f"expect.timeline: {image.pool}'s oracle has no zpool-history-il.txt to judge it by")
        for kind, alt in expect.get("by_group_kind", {}).items():
            if kind not in GROUP_KINDS:
                out.append(f"expect.by_group_kind: {kind!r} is no kind of group ({sorted(GROUP_KINDS)})")
            out += check_outcome(alt, f"expect.by_group_kind.{kind}")
        volumes = expect.get("volumes", "all")
        if volumes != "all":
            if not isinstance(volumes, list) or not volumes:
                out.append("expect.volumes is `all` or a list of volumes")
            else:
                out += [f"expect.volumes: no volume {v!r} in the oracle"
                        for v in volumes if v not in image.volumes]
        evidence = expect.get("evidence", [])
        if not isinstance(evidence, list) or not all(isinstance(e, str) for e in evidence):
            out.append("expect.evidence is a list of strings")

    if not isinstance(m.get("damage", []), list):
        return out
    out += check_redundancy(redundancy.every_member(m, list(image.members)), image)

    recovery = m.get("recovery", {})
    out += [f"recovery: key {k!r} is not in the format" for k in recovery if k not in RECOVERY_KEYS]
    if "hints" in recovery and recovery["hints"] != "layout":
        out.append("recovery.hints is `layout`: the pool's layout as its oracle records it")
    if recovery.get("order", "as-is") not in ("as-is", "reversed"):
        out.append("recovery.order is `as-is` or `reversed`")
    for flag in ("search_order", "roots"):
        if flag in recovery and not isinstance(recovery[flag], bool):
            out.append(f"recovery.{flag} is true or false")
    for needs_hints in ("order", "search_order"):
        if needs_hints in recovery and "hints" not in recovery:
            out.append(f"recovery.{needs_hints} needs hints: an order is the layout's")
    if "key" in recovery and recovery["key"] not in ("wrong", "none"):
        out.append("recovery.key is `wrong` or `none`")
    for spec in recovery.get("assume_members", []):
        found, _ = check_member_spec(spec, image)
        out += [f"recovery.assume_members: {e}" for e in found]
    return out


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    # Every oracle here, under the name of its pool (all the images of
    # it: `golden` is image-v1's oracle/golden and golden-v2's
    # oracle/golden-v2) and under its image's tag (that one alone).
    images = {}
    for d in sorted(os.listdir(os.path.join(root, "oracle"))):
        path = os.path.join(root, "oracle", d)
        if not os.path.exists(os.path.join(path, "layout.json")):
            continue
        image = Image(path)
        images.setdefault(image.pool, []).append(image)
        if image.tag and image.tag != image.pool:
            images.setdefault(image.tag, []).append(image)
    folder = os.path.join(root, "manifests")
    files = sorted(f for f in os.listdir(folder) if f.endswith(".toml"))
    failed = 0
    for f in files:
        findings = lint(os.path.join(folder, f), images)
        for e in findings:
            print(f"manifests/{f}: {e}")
        failed += bool(findings)
    readme = open(os.path.join(folder, "README.md")).read()
    said = re.search(r"The (\d+) manifests", readme)
    if said and int(said.group(1)) != len(files):
        print(f"manifests/README.md: says {said.group(1)} manifests, and there are {len(files)}")
        failed += 1
    print(f"{len(files)} manifest(s), {failed} with findings")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
