"""Recompute published scores from page-level edit counts. Python 3.10+."""
import csv
import math
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(label, records, ids, summary, keys, id_key, counts=("ce","we","nc","nw")):
    found = [Path(row[id_key]).stem for row in records]
    require(len(found) == len(ids) and set(found) == ids, label + " page IDs")
    ce, we, nc, nw = [[int(r[k]) for r in records] for k in counts]
    require(min(nc + nw) > 0 and min(ce + we) >= 0, label + " invalid counts")
    actual = [100 * sum(ce) / sum(nc), 100 * sum(we) / sum(nw),
              100 * mean(a/b for a,b in zip(ce,nc)),
              100 * mean(a/b for a,b in zip(we,nw))]
    for key, value in zip(keys, actual[:len(keys)]):
        require(math.isclose(float(summary[key]), value, abs_tol=1e-7), label + " " + key)
    print(f"{label:30} {len(found):3} {actual[0]:8.2f} {actual[1]:8.2f}")


def main():
    split = rows("data/dataset_split.csv")
    require(Counter(x["split"] for x in split) == {"dev":30, "test":20}, "split sizes")
    ids = {s:{Path(x["image"]).stem for x in split if x["split"]==s} for s in ("dev","test")}
    require(len(ids["dev"] | ids["test"]) == 50, "overlap or duplicates")
    require(all(Path(x["image"]).stem == Path(x["ground_truth"]).stem for x in split), "reference IDs")
    print("Run                              n    CER %    WER %")
    dev = rows("results/dev/dev_pages.csv")
    keys = ("CER","WER","macro_CER","macro_WER")
    models = rows("results/dev/dev_baselines_verified.csv")
    require(len(models)==4 and len(dev)==120, "baseline coverage")
    for summary in models:
        model = summary["model"]
        verify("dev / "+model, [r for r in dev if r["model"]==model], ids["dev"],
               summary, [k+"_pct" for k in keys], "id")
    transforms = rows("results/dev/preprocessing_pages.csv")
    require(len(transforms)==150, "preprocessing coverage")
    for summary in rows("results/dev/preprocessing.csv"):
        method = summary["method"]
        name = method.removeprefix("ocr_formatting_").removesuffix("_results")
        verify("dev / "+name, [r for r in transforms if r["method"]==method],
               ids["dev"],summary,("CER_pct","WER_pct"),"image")
    column = {r["metric"]:r["all_dev"] for r in rows("results/dev/column_summary.csv")}
    for label in ("full","auto"):
        verify("columns / "+label,rows("results/dev/column_pages.csv"),ids["dev"],column,
               [label+"_"+k for k in ("CER_micro","WER_micro","CER_macro","WER_macro")],
               "image",(label+"_ce",label+"_we","chars","words"))
    pilot = rows("results/dev/pilot_pages.csv")
    subset = {r["page"] for r in pilot}
    require(len(subset)==13 and subset <= ids["dev"], "pilot subset")
    for summary in rows("results/dev/resolution_pilot.csv"):
        method = summary["method"]
        verify("pilot / "+method, pilot, subset, summary, keys, "page",
               (method+"_ce", method+"_we", "chars", "words"))
    test = rows("results/test/comparison_test.csv")
    require([r["method"] for r in test]==["baseline","highres","highres_post"], "test methods")
    for summary in test:
        method = summary["method"]
        predictions = rows(f"results/test/{method}.csv")
        verify("test / "+method, predictions, ids["test"], summary, keys, "image")
    print("All checks passed.")


if __name__ == "__main__":
    main()
