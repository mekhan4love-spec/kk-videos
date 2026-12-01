"""Load the story's beat frames for audio scripts, straight from web/beats.js (one source of truth).

    from beats_load import load_beats
    B, TOTAL, W = load_beats("../web")      # B.crash -> frame, W = [{"w","f"}] word frames
"""
import json, os, subprocess
from types import SimpleNamespace


def load_beats(webdir="../web"):
    webdir = os.path.abspath(webdir)
    js = ("Promise.all([import('file://%s/beats.js'), import('file://%s/words.js').catch(()=>({W:[]}))])"
          ".then(([b,w])=>console.log(JSON.stringify({B:b.B, TOTAL:b.TOTAL, W:w.W||[]})))") % (webdir, webdir)
    out = subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    return SimpleNamespace(**d["B"]), d["TOTAL"], d["W"]
