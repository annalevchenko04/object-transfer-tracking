#!/usr/bin/env python3
"""
Collect all analysis session folders into ONE compact summary.

Usage:
    python collect_summary.py <root_folder> [--out summary_out] [--frames]

<root_folder> is searched recursively for folders that contain metadata.json
(each such folder = one analysed video, with transfers.json,
object_history.json, trajectories.csv, tracked*.mp4 next to it).

Outputs (in --out, default ./summary_out):
    summary_all.json   <- upload THIS file to Claude
    summary_all.md     <- the same numbers as readable tables
    frames/            <- only with --frames: a few annotated frames per video
                          (middle frame + one frame at each transfer/release),
                          needs opencv-python (pip install opencv-python)
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter, defaultdict

SHORT_TRACK_S = 0.3      # same "short track" limit as the report (Table 9)
START_STATE_S = 0.7      # acquisitions before this = starting state


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def load_csv(path):
    try:
        with open(path, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except Exception:
        return []


def pct(n, d):
    return round(100.0 * n / d, 1) if d else 0.0


def analyse_session(folder):
    meta = load_json(os.path.join(folder, "metadata.json"), {})
    transfers = load_json(os.path.join(folder, "transfers.json"), [])
    history = load_json(os.path.join(folder, "object_history.json"), {})
    rows = load_csv(os.path.join(folder, "trajectories.csv"))
    summ = meta.get("summary", {})

    # --- possession states over all trajectory observations
    states = Counter(r.get("association_status", "") for r in rows)
    n_obs = len(rows)
    state_pct = {k: pct(states.get(k, 0), n_obs)
                 for k in ("held", "unheld", "ambiguous", "unknown")}

    # --- tracks: lengths, classes, class flips
    classes_per_id = defaultdict(set)
    for r in rows:
        classes_per_id[r["object_id"]].add(r["object_class"])
    class_flip_ids = sorted(i for i, c in classes_per_id.items() if len(c) > 1)

    durations = {}
    for oid, h in history.items():
        durations[oid] = round(h["last_seen"] - h["first_seen"], 3)
    short = [oid for oid, d in durations.items() if d < SHORT_TRACK_S]
    track_classes = Counter(h["object_class"] for h in history.values())
    tracks_with_holder = [oid for oid, h in history.items() if h.get("holder_history")]

    # --- events
    events = []
    for e in transfers:
        events.append({
            "object_id": e["object_id"],
            "class": e["object_class"],
            "type": e["event_type"],
            "from": e["from_person"],
            "to": e["to_person"],
            "t": e["timestamp"],
            "confirmed": e["confirmed_at"],
            "start_state": e["event_type"] == "acquisition" and e["timestamp"] < START_STATE_S,
        })
    ev_counts = Counter(e["type"] for e in events)
    real_acq = sum(1 for e in events if e["type"] == "acquisition" and not e["start_state"])

    # duplicate-looking acquisitions: same person, same class, within 0.5 s
    dup_suspects = []
    acq = sorted((e for e in events if e["type"] == "acquisition"), key=lambda e: e["t"])
    for a, b in zip(acq, acq[1:]):
        if a["to"] == b["to"] and a["class"] == b["class"] and abs(b["t"] - a["t"]) <= 0.5:
            dup_suspects.append([a["object_id"], b["object_id"], a["to"], a["t"], b["t"]])

    persons = sorted({p for e in transfers for p in (e["from_person"], e["to_person"])
                      if p is not None})

    return {
        "session_folder": os.path.basename(os.path.normpath(folder)),
        "video": summ.get("video") or meta.get("video_name"),
        "model": meta.get("model"),
        "confidence": meta.get("confidence"),
        "target_classes": meta.get("target_classes"),
        "frames": summ.get("frames"),
        "duration_s": summ.get("duration_seconds"),
        "processing_s": summ.get("processing_seconds"),
        "fps": summ.get("processing_fps"),
        "person_tracks": summ.get("person_tracks"),
        "object_tracks": summ.get("object_tracks", len(history)),
        "object_classes": summ.get("object_classes"),
        "object_frame_coverage_pct": summ.get("object_frame_coverage_pct"),
        "acquisitions": ev_counts.get("acquisition", 0),
        "transfers": ev_counts.get("transfer", 0),
        "releases": ev_counts.get("release", 0),
        "meta_acq_transfers_releases": [summ.get("acquisitions"), summ.get("transfers"),
                                        summ.get("releases")],
        "start_state_acquisitions": sum(1 for e in events if e["start_state"]),
        "non_start_acquisitions": real_acq,
        "persons_in_events": persons,
        "trajectory_observations": n_obs,
        "possession_pct": state_pct,
        "short_tracks_lt_0.3s": len(short),
        "track_classes": dict(track_classes),
        "class_flip_track_ids": class_flip_ids,
        "tracks_with_a_holder": len(tracks_with_holder),
        "longest_tracks_s": sorted(durations.items(), key=lambda kv: -kv[1])[:5],
        "duplicate_acquisition_suspects": dup_suspects,
        "events": events,
    }


def save_frames(folder, session_name, events, out_dir):
    try:
        import cv2
    except ImportError:
        print("  (frames skipped: pip install opencv-python)")
        return []
    video = None
    for name in ("tracked_web.mp4", "tracked.mp4"):
        p = os.path.join(folder, name)
        if os.path.exists(p):
            video = p
            break
    if not video:
        return []
    cap = cv2.VideoCapture(video)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    wanted = [("mid", (total // 2) / fps)]
    for e in events:
        if e["type"] in ("transfer", "release"):
            wanted.append((f"{e['type']}_obj{e['object_id']}_before", max(e["t"] - 0.3, 0)))
            wanted.append((f"{e['type']}_obj{e['object_id']}_after", e["confirmed"] + 0.2))
    saved = []
    os.makedirs(out_dir, exist_ok=True)
    for label, t in wanted:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000.0)
        ok, frame = cap.read()
        if not ok:
            continue
        h, w = frame.shape[:2]
        if w > 960:
            frame = cv2.resize(frame, (960, int(h * 960 / w)))
        fn = f"{session_name}__{label}_{t:.2f}s.jpg"
        cv2.imwrite(os.path.join(out_dir, fn), frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
        saved.append(fn)
    cap.release()
    return saved


def to_markdown(results):
    L = []
    L.append("## Per-video overview\n")
    L.append("| Video | Frames | Dur (s) | FPS | Proc (s) | Person trk | Object trk | Short trk (<0.3 s) | "
             "Obj. frames % | Acq | Trans | Rel | Start-state acq |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in results:
        L.append(f"| {r['video']} | {r['frames']} | {r['duration_s']} | {r['fps']} | {r['processing_s']} | "
                 f"{r['person_tracks']} | {r['object_tracks']} | {r['short_tracks_lt_0.3s']} | "
                 f"{r['object_frame_coverage_pct']} | {r['acquisitions']} | {r['transfers']} | "
                 f"{r['releases']} | {r['start_state_acquisitions']} |")
    L.append("\n## Possession states (% of trajectory observations)\n")
    L.append("| Video | Observations | Held | Unheld | Ambiguous | Unknown |")
    L.append("|---|---|---|---|---|---|")
    for r in results:
        p = r["possession_pct"]
        L.append(f"| {r['video']} | {r['trajectory_observations']} | {p['held']} | {p['unheld']} | "
                 f"{p['ambiguous']} | {p['unknown']} |")
    L.append("\n## Track quality\n")
    L.append("| Video | Track classes | Class-flip IDs | Duplicate-acquisition suspects |")
    L.append("|---|---|---|---|")
    for r in results:
        L.append(f"| {r['video']} | {r['track_classes']} | {r['class_flip_track_ids']} | "
                 f"{r['duplicate_acquisition_suspects']} |")
    L.append("\n## Events\n")
    for r in results:
        L.append(f"**{r['video']}**\n")
        if not r["events"]:
            L.append("_no events_\n")
            continue
        L.append("| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |")
        L.append("|---|---|---|---|---|---|---|---|")
        for e in r["events"]:
            L.append(f"| {e['object_id']} | {e['class']} | {e['type']} | {e['from']} | {e['to']} | "
                     f"{e['t']} | {e['confirmed']} | {'yes' if e['start_state'] else ''} |")
        L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--out", default="summary_out")
    ap.add_argument("--frames", action="store_true",
                    help="also save a few annotated frames per video")
    a = ap.parse_args()

    folders = []
    for dirpath, _dirs, files in os.walk(a.root):
        if "metadata.json" in files:
            folders.append(dirpath)
    if not folders:
        sys.exit(f"No metadata.json found under {a.root}")

    results = []
    for f in sorted(folders):
        print("Reading", f)
        r = analyse_session(f)
        if a.frames:
            r["saved_frames"] = save_frames(f, r["session_folder"], r["events"],
                                            os.path.join(a.out, "frames"))
        results.append(r)
    results.sort(key=lambda r: str(r["video"]))

    # warn about the same video analysed twice (e.g. several runs of one clip)
    dup = [v for v, c in Counter(r["video"] for r in results).items() if c > 1]
    if dup:
        print("WARNING: these videos have more than one session folder:", dup)

    totals = {
        "videos": len(results),
        "duration_s": round(sum(r["duration_s"] or 0 for r in results), 2),
        "frames": sum(r["frames"] or 0 for r in results),
        "processing_s": round(sum(r["processing_s"] or 0 for r in results), 2),
        "object_tracks": sum(r["object_tracks"] or 0 for r in results),
        "short_tracks": sum(r["short_tracks_lt_0.3s"] for r in results),
        "acquisitions": sum(r["acquisitions"] for r in results),
        "transfers": sum(r["transfers"] for r in results),
        "releases": sum(r["releases"] for r in results),
        "start_state_acquisitions": sum(r["start_state_acquisitions"] for r in results),
        "trajectory_observations": sum(r["trajectory_observations"] for r in results),
    }
    if totals["processing_s"]:
        totals["overall_fps"] = round(totals["frames"] / totals["processing_s"], 2)
    totals["models_seen"] = sorted({f"{r['model']} @ conf {r['confidence']}" for r in results})

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "summary_all.json"), "w", encoding="utf-8") as f:
        json.dump({"totals": totals, "videos": results}, f, indent=1)
    with open(os.path.join(a.out, "summary_all.md"), "w", encoding="utf-8") as f:
        f.write(f"# Totals\n\n```\n{json.dumps(totals, indent=1)}\n```\n\n")
        f.write(to_markdown(results))
    print(f"\nDone: {len(results)} videos -> {os.path.join(a.out, 'summary_all.json')}")


if __name__ == "__main__":
    main()